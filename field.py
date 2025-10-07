from sqlalchemy import create_engine, Column, Integer, String, Float, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import csv

Base = declarative_base()

class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    faculty = Column(String, nullable=False)
    course = Column(Integer, nullable=False)
    grade = Column(Float, nullable=False)

    def __repr__(self):
        return f"<Student(name='{self.name}', faculty='{self.faculty}', course={self.course}, grade={self.grade})>"

class StudentDB:
    def __init__(self, db_url='sqlite:///students.db'):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def insert_student(self, name, faculty, course, grade):
        session = self.Session()
        student = Student(name=name, faculty=faculty, course=course, grade=grade)
        session.add(student)
        session.commit()
        session.close()

    def select_all(self):
        session = self.Session()
        students = session.query(Student).all()
        session.close()
        return students

    def load_from_csv(self, filename):
        session = self.Session()
        with open(filename, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                student = Student(
                    name=row['name'],
                    faculty=row['faculty'],
                    course=int(row['course']),
                    grade=float(row['grade'])
                )
                session.add(student)
        session.commit()
        session.close()

    def get_students_by_faculty(self, faculty_name):
        session = self.Session()
        students = session.query(Student).filter(Student.faculty == faculty_name).all()
        session.close()
        return students

    def get_unique_courses(self):
        session = self.Session()
        courses = session.query(Student.course).distinct().all()
        session.close()
        return [c[0] for c in courses]

    def get_avg_grade_by_faculty(self, faculty_name):
        session = self.Session()
        avg_grade = session.query(func.avg(Student.grade)).filter(Student.faculty == faculty_name).scalar()
        session.close()
        return avg_grade

if __name__ == "__main__":
    db = StudentDB()

    # Загружаем данные из CSV (students.csv должен лежать рядом с этим файлом)
    db.load_from_csv('students.csv')

    print("=== Все студенты ===")
    for s in db.select_all():
        print(s)

    print("\n=== Студенты ФКН ===")
    for s in db.get_students_by_faculty('ФКН'):
        print(s)

    print("\n=== Уникальные курсы ===")
    print(db.get_unique_courses())

    print("\n=== Средний балл по ФКН ===")
    print(db.get_avg_grade_by_faculty('ФКН'))
