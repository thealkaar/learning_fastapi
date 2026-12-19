from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class StudentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    class_number: int = Field(gt=1, lt=12)
    school: str


@app.post("/students")
def create_student(student: StudentCreate):
    return {
        "message": "Student created successfully",
        "student": student
    }




# student = Student(
#     name= "Alok Kumar",
#     age = "10",
#     school="Red Rose Education Centre"
# )
# print(student)