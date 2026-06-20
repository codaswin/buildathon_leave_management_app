from fastapi import FastAPI
from sqlalchemy.orm import Session
from fastapi import Depends

import models
import schemas
import crud

from database import Base
from database import engine
from database import SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


@app.post("/employee")
def create_employee(employee: schemas.EmployeeCreate):
    db = SessionLocal()

    return crud.create_employee(db, employee)


@app.post("/leave/apply")
def apply_leave(leave: schemas.LeaveCreate):
    db = SessionLocal()

    return crud.apply_leave(db, leave)


@app.get("/leave/history/{employee_id}")
def leave_history(employee_id: int):

    db = SessionLocal()

    return crud.get_leave_history(db, employee_id)


@app.get("/leave/pending")
def pending_requests():

    db = SessionLocal()

    return crud.get_pending_requests(db)


@app.get("/leave/all")
def all_leaves():

    db = SessionLocal()

    return crud.get_all_leaves(db) 


@app.put("/leave/approve/{leave_id}")
def approve_leave(leave_id: int):

    db = SessionLocal()

    return crud.approve_leave(db, leave_id)


@app.put("/leave/reject/{leave_id}")
def reject_leave(leave_id: int):

    db = SessionLocal()

    return crud.reject_leave(db, leave_id)
