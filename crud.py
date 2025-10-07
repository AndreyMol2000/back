from sqlalchemy.orm import Session
from models import Student, User
from schemas import StudentCreate, StudentUpdate
from utils import hash_password, verify_password
import csv
import redis
import json

# Redis для кеширования
r = redis.Redis(host='localhost', port=6379, db=0)

class DB:
    def __init__(self, db: Session):
        self.db = db

    # ===== Students CRUD =====
    def get_all_students(self):
        cache_key = "all_students"
        cached = r.get(cache_key)
        if cached:
            return json.loads(cached)
        students = self.db.query(Student).all()
        result = [s.__dict__ for s in students]
        for rkey in result:
            rkey.pop("_sa_instance_state", None)
        r.set(cache_key, json.dumps(result), ex=60)
        return result

    def get_student_by_id(self, student_id):
        cache_key = f"student_{student_id}"
        cached = r.get(cache_key)
        if cached:
            return json.loads(cached)
        student = self.db.query(Student).filter(Student.id == student_id).first()
        if student:
            result = student.__dict__
            result.pop("_sa_instance_state", None)
            r.set(cache_key, json.dumps(result), ex=60)
            return result
        return None

    def create_student(self, data: StudentCreate):
        student = Student(**data.dict())
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        r.delete("all_students")  # invalidate cache
        return student

    def update_student(self, student_id, data: StudentUpdate):
        student = self.db.query(Student).filter(Student.id == student_id).first()
        if not student:
            return None
        for field, value in data.dict(exclude_unset=True).items():
            setattr(student, field, value)
        self.db.commit()
        self.db.refresh(student)
        r.delete("all_students")
        r.delete(f"student_{student_id}")
        return student

    def delete_students(self, ids: list[int]):
        self.db.query(Student).filter(Student.id.in_(ids)).delete(synchronize_session=False)
        self.db.commit()
        r.delete("all_students")
        for id_ in ids:
            r.delete(f"student_{id_}")

    def load_students_from_csv(self, path: str):
        with open(path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                student = Student(
                    name=row['name'],
                    faculty=row['faculty'],
                    course=int(row['course']),
                    grade=float(row['grade'])
                )
                self.db.add(student)
            self.db.commit()
        r.delete("all_students")
