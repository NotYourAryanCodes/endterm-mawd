import sqlite3
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

DB = Path(__file__).resolve().parents[1] / "college.db"
BASE = Path(__file__).resolve().parents[1]
app = FastAPI()
templates = Jinja2Templates(directory=str(BASE / "templates"))

@app.get("/students/{student_id}", response_class=HTMLResponse)
def student_detail(request: Request, student_id: int):
    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        student = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()
    if student is None:
        return templates.TemplateResponse(
            request, "not_found.html", {"message": "Student not found"},
            status_code=404,
        )
    return templates.TemplateResponse(
        request, "detail.html",
        {"student": dict(student),
         "result": "Pass" if student["marks"] >= 33 else "Fail"},
    )
