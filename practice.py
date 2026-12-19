from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class StudentResponse(BaseModel):
    sid: int
    name: str
    school: str

students = [
    {"sid":1 , "name": "alok kumar", "class": 8, "school": "Red Rose Education Centre"},
    {"sid":2 , "name": "aman singh", "class": 7, "school": "Pink Rose Education Centre"},
    {"sid":3 , "name": "priya pratap", "class": 6, "school": "Green Rose Education Centre"},
    {"sid":4 , "name": "rohan rathi", "class": 8, "school": "Blue Rose Education Centre"},
]

@app.get("/")
def home():
    return [

        {"message": "Hello this is practice session of fastapi by alok kumar"}
    ]

@app.get("/students")
def get_students():
    return students

@app.get("/students/{sid}", response_model=StudentResponse)
def get_student(sid: int):
    for student in students:
        if student["sid"] == sid:
            return student
    return {
        "message": "sorry, student is not present with this student id"
    }

@app.get("/search-student")
def search_student(class_number: int):
    stu_list = []
    for student in students:
        if(student["class"] == class_number):
            stu_list.append(student)
    return stu_list

@app.get("/school")
def search_by_school(search_school: str):
    stu_list = []
    for student in students:
        if(student["school"] == search_school):
            stu_list.append(student)
    return stu_list