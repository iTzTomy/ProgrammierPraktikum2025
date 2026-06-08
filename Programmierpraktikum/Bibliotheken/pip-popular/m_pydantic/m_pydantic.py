import pydantic
import dataclasses
from datetime import datetime
import json

# A1
@dataclasses.dataclass
class GradeEntry:
    name: str
    course: str
    grade: float
    date: datetime

a = GradeEntry("Alan Turing", "ALP-1", 2.0, datetime(2025, 5, 5, 11, 30, 0))
print("A1:", a)


# A2
a_dict = dataclasses.asdict(a)
print("\nA2:", a_dict)


# A3
a_json = json.dumps(a_dict, default=str)
print("\nA3:", a_json)


# A4
a_parsed_dict = json.loads(a_json)
a_parsed = GradeEntry(**a_parsed_dict)
print("\nA4:", a_parsed)
print("A4 type of date:", type(a_parsed.date))


# A5
class GradeEntry2(pydantic.BaseModel):
    name: str
    course: str
    grade: float
    date: datetime


# A6
c = GradeEntry2(name="Alan Turing", course="ALP-1", grade=2.0, date=datetime(2025, 5, 5, 11, 30, 0))


# A7
c_json = c.model_dump_json()
print("\nA7:", c_json)


# A8
c_parsed = GradeEntry2.model_validate_json(c_json)


# A9
print("\nA9:", c_parsed)
print("A9 type of date:", type(c_parsed.date))

