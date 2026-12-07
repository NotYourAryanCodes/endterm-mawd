import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Student(BaseModel):
    name: str
    course: str
    city: str
    marks: int = Field(ge=0, le=100)

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    con = sqlite3.connect("college.db")
    cursor = con.cursor()

    cursor.execute(
        "UPDATE students SET name=?, course=?, city=?, marks=? WHERE id=?",
        (student.name, student.course, student.city, student.marks, student_id)
    )

    if cursor.rowcount == 0:
        con.close()
        raise HTTPException(status_code=404, detail="Student not found")

    con.commit()
    con.close()

    return {"message": "Student updated"}

#422
