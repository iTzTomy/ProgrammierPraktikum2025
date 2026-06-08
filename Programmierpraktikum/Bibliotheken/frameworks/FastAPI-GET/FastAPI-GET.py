from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime


# A1 & A6
app = FastAPI()

@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, World!"}


# A7
class Greetings(BaseModel):
    hello: str


# A8 & A10 & A10
@app.get("/hello")
def hello(name: str = "World") -> Greetings:
    return Greetings(hello=name)


# A13
class GradeEntry(BaseModel):
    name: str
    course: str
    grade: float
    date: datetime


# A14
fake_db: list[GradeEntry] = [
    GradeEntry(name="Alice", course="Math", grade=1.7, date=datetime(2024, 4, 10)),
    GradeEntry(name="Bob", course="Physics", grade=2.3, date=datetime(2024, 4, 12)),
    GradeEntry(name="Charlie", course="Physics", grade=1.3, date=datetime(2024, 4, 15)),
    GradeEntry(name="Bob", course="Math", grade=2.0, date=datetime(2024, 4, 18)),
    GradeEntry(name="Alice", course="Physics", grade=1.0, date=datetime(2024, 4, 20)),
]


# A15
@app.get("/grades")
def read_grades() -> list[GradeEntry]:
    return fake_db


# A16
@app.get("/students")
def read_students() -> set[str]:
    return {entry.name for entry in fake_db}


# A17
@app.get("/courses")
def read_courses() -> set[str]:
    return {entry.course for entry in fake_db}


# A19
@app.get("/students/{name}")
def read_grades_of_student(name: str) -> list[GradeEntry]:
    return [entry for entry in fake_db if entry.name == name]


# A20
@app.get("/courses/{name}")
def read_grades_of_course(name: str) -> list[GradeEntry]:
    return [entry for entry in fake_db if entry.course == name]
