import sqlite3
from fastapi import FastAPI

app = FastAPI()

@app.get("/students")
def list_students(city: str = None, min_marks: int = None):
    con = sqlite3.connect("college.db")
    cursor = con.cursor()

    query = "SELECT * FROM students WHERE 1=1"
    values = []

    if city:
        query += " AND city = ?"
        values.append(city)

    if min_marks is not None:
        query += " AND marks >= ?"
        values.append(min_marks)

    cursor.execute(query, values)
    rows = cursor.fetchall()
    con.close()

    return rows
