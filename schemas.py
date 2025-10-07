from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    faculty: str
    course: int
    grade: float

class StudentUpdate(BaseModel):
    name: str | None = None
    faculty: str | None = None
    course: int | None = None
    grade: float | None = None

class UserCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
