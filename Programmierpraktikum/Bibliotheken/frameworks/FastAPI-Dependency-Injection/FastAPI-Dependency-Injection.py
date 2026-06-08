from fastapi import FastAPI, Query, Depends
from typing import Annotated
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


# A3
class Pagination(BaseModel):
    page: int
    limit: int
 
    @property
    def start(self) -> int:
        return self.page * self.limit
 
    @property
    def end(self) -> int:
        return self.start + self.limit
    

# A4
def pagination_params(
    page: int = Query(default=0, ge=0),
    limit: int = Query(default=2, gt=0, le=10),
) -> Pagination:
    return Pagination(page=page, limit=limit)


#A5
PaginationDep = Annotated[Pagination, Depends(pagination_params)]


fake_db: list[GradeEntry] = [
    GradeEntry(name="Alice", course="Math", grade=1.7, date=datetime(2024, 4, 10)),
    GradeEntry(name="Bob", course="Physics", grade=2.3, date=datetime(2024, 4, 12)),
    GradeEntry(name="Charlie", course="Physics", grade=1.3, date=datetime(2024, 4, 15)),
    GradeEntry(name="Bob", course="Math", grade=2.0, date=datetime(2024, 4, 18)),
    GradeEntry(name="Alice", course="Physics", grade=1.0, date=datetime(2024, 4, 20)),
]


# A1 & A2 & A6
@app.get("/grades")
def read_grades(pagination: PaginationDep) -> list[GradeEntry]:
    return fake_db[pagination.start:pagination.end]


# A7
@app.get("/students")
def read_students(pagination: PaginationDep) -> set[str]:
    names = list({entry.name for entry in fake_db})
    return set(names[pagination.start:pagination.end])
 
@app.get("/courses")
def read_courses(pagination: PaginationDep) -> set[str]:
    courses = list({entry.course for entry in fake_db})
    return set(courses[pagination.start:pagination.end])





@app.get("/students/{name}")
def read_grades_of_student(name: str) -> list[GradeEntry]:
    return [entry for entry in fake_db if entry.name == name]


@app.get("/courses/{name}")
def read_grades_of_course(name: str) -> list[GradeEntry]:
    return [entry for entry in fake_db if entry.course == name]
