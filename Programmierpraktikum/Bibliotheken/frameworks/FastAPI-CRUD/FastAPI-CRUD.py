from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from datetime import datetime


app = FastAPI()


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Hello, World!"}


class Greetings(BaseModel):
    hello: str


@app.get("/hello")
def hello(name: str = "World") -> Greetings:
    return Greetings(hello=name)


class GradeEntry(BaseModel):
    name: str
    course: str
    grade: float
    date: datetime


# A6
class GradeEntryCreate(BaseModel):
    name: str
    course: str
    grade: float


fake_db: list[GradeEntry] = [
    GradeEntry(name="Alice", course="Math", grade=1.7, date=datetime(2024, 4, 10)),
    GradeEntry(name="Bob", course="Physics", grade=2.3, date=datetime(2024, 4, 12)),
    GradeEntry(name="Charlie", course="Physics", grade=1.3, date=datetime(2024, 4, 15)),
    GradeEntry(name="Bob", course="Math", grade=2.0, date=datetime(2024, 4, 18)),
    GradeEntry(name="Alice", course="Physics", grade=1.0, date=datetime(2024, 4, 20)),
]


@app.get("/grades")
def read_grades() -> list[GradeEntry]:
    return fake_db


@app.get("/students")
def read_students() -> set[str]:
    return {entry.name for entry in fake_db}


@app.get("/courses")
def read_courses() -> set[str]:
    return {entry.course for entry in fake_db}


@app.get("/students/{name}")
def read_grades_of_student(name: str) -> list[GradeEntry]:
    return [entry for entry in fake_db if entry.name == name]


@app.get("/courses/{name}")
def read_grades_of_course(name: str) -> list[GradeEntry]:
    return [entry for entry in fake_db if entry.course == name]


# A1 & A2 & A3 & A4 & A5 & A7 & A9
@app.post("/grade", status_code=201)
def create_grade_entry(data: GradeEntryCreate) -> GradeEntry:
    # A7: prufe ob schon existiert
    for entry in fake_db:
        if entry.name == data.name and entry.course == data.course:
            # A9: Code 409 statt 500
            raise HTTPException(status_code=409, detail="Entry already exists.")
    # A7: aktuele datum verwenden
    new_entry = GradeEntry(name=data.name, course=data.course,
                           grade=data.grade, date=datetime.now())
    # A5: in die Liste fake_db hinzufuegen
    fake_db.append(new_entry)
    # A7: erstellten Eintrag zurueckgeben
    return new_entry
 
 
# A10
@app.patch("/grade")
def update_grade_entry(data: GradeEntryCreate) -> GradeEntry:
    for index, entry in enumerate(fake_db):
        if entry.name == data.name and entry.course == data.course:
            # date neu setzen und Eintrag ersetzen
            updated = GradeEntry(name=data.name, course=data.course,
                                 grade=data.grade, date=datetime.now())
            fake_db[index] = updated
            return updated

    raise HTTPException(status_code=404, detail="Entry not found.")
 
 
# A11
@app.delete("/grade", status_code=204)
def delete_grade_entry(student_name: str, course_name: str):
    for index, entry in enumerate(fake_db):
        if entry.name == student_name and entry.course == course_name:
            del fake_db[index]
            return

    raise HTTPException(status_code=404, detail="Entry not found.")
