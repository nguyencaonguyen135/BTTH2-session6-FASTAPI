from typing import Optional
from fastapi import FastAPI, HTTPException

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

@app.get("/students")
def get_students(keyword: Optional[str] = None, min_age: Optional[int] = None, max_age: Optional[int] = None):
    result = students
    if keyword:
        kw = keyword.lower()
        result = [s for s in result if kw in s["name"].lower() or kw in s["code"].lower() or kw in s["email"].lower()]
    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]
    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]
    return result

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s["id"] == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.post("/students", status_code=201)
def create_student(student: dict):
    if not student.get("name") or not student.get("code") or not student.get("email"):
        raise HTTPException(status_code=400, detail="Name, Code, and Email cannot be empty")
    if student.get("age", 0) <= 0:
        raise HTTPException(status_code=400, detail="Age must be greater than 0")
    if any(s["code"] == student["code"] for s in students):
        raise HTTPException(status_code=400, detail="Student code already exists")
        
    student["id"] = max([s["id"] for s in students]) + 1 if students else 1
    students.append(student)
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_data: dict):
    for s in students:
        if s["id"] == student_id:
            if "code" in updated_data and updated_data["code"] != s["code"]:
                if any(x["code"] == updated_data["code"] for x in students):
                    raise HTTPException(status_code=400, detail="Student code already exists")
            s.update({k: v for k, v in updated_data.items() if v is not None})
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i, s in enumerate(students):
        if s["id"] == student_id:
            return {"message": "Deleted", "student": students.pop(i)}
    raise HTTPException(status_code=404, detail="Student not found")