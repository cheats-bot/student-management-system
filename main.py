from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

import database
from models import Student, StudentCreate


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(title="Student Management System", lifespan=lifespan)


@app.post("/students", response_model=Student, status_code=201)
def add_student(student: StudentCreate):
    return database.add_student(student.name, student.marks)


@app.get("/students", response_model=list[Student])
def view_students():
    return database.get_students()


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if not database.delete_student(student_id):
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": f"Student {student_id} deleted"}
