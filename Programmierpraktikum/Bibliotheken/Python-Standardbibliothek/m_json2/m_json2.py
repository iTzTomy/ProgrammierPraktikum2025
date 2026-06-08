import json

# A1
with open("m_json_student2.json", "r", encoding="utf-8") as f:
    data = json.load(f)


# A2
def hat_uni(json, studentname: str, wochentag: str) -> bool:
    for student in json.get("Students"):
        if student.get("Name") == studentname:
            for zeiten in student.get("LectureTimes").values():
                if zeiten and wochentag in (zeiten.get("Day1"), zeiten.get("Day2")):
                    return True
            return False
    return False


# A3
print("Max Donnerstag:", hat_uni(data, "Max", "Donnerstag"))
print("Max Freitag:", hat_uni(data, "Max", "Freitag"))


# A4
def setze_wunschnote(json, studentname: str, fachname: str, wunschnote: float):
    for student in json["Students"]:
        if student["Name"] == studentname:
            grades = student.get("DesiredGrades")
            if grades is not None and fachname in grades:
                grades[fachname] = wunschnote
            return
        

# A5
setze_wunschnote(data, "Max", "LineareAlgebra", 2.3)


# A6
with open("m_json_student2.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)