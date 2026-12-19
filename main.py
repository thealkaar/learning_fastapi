
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

students_list = []


class StudentCreate(BaseModel):
    name: str = Field(min_length=3)
    age: int = Field(ge=5, le=25)
    class_number: int = Field(ge=1, le=12)
    school: str = Field(min_length=3)
    email: EmailStr


@app.get("/")
def home():
    return {"message": "Welcome to College Management API"}


@app.get("/students")
def get_students():
    return students_list


@app.get("/courses")
def get_courses():
    return [
        {"id": 101, "name": "Data Structures"},
        {"id": 102, "name": "Database Management"}
    ]


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students_list:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@app.get("/search-students")
def search_students(branch: str):
    return {
        "message": f"Searching for students in {branch}"
    }


@app.post("/students", status_code=201)
def create_student(student: StudentCreate):

    student_data = student.model_dump()

    student_data["id"] = len(students_list) + 1

    students_list.append(student_data)

    return {
        "message": "Student added successfully",
        "student": student_data
    }

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students_list:
        if(student["id"] == student_id):
            students_list.remove(student)
    raise HTTPException(
        status_code=404,
        detail="student not found"

    )