from sqlalchemy.orm import Session

import models
import schemas


def create_employee(db: Session, employee: schemas.EmployeeCreate):

    db_employee = models.Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        role=employee.role
    )

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


def apply_leave(db: Session, leave: schemas.LeaveCreate):

    db_leave = models.LeaveRequest(
        employee_id=leave.employee_id,
        leave_type=leave.leave_type,
        start_date=leave.start_date,
        end_date=leave.end_date,
        reason=leave.reason
    )

    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)

    return db_leave


def get_leave_history(db: Session, employee_id: int):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.employee_id == employee_id
    ).all()


def get_pending_requests(db: Session):

    return db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.status == "Pending"
    ).all()

def get_all_leaves(db: Session):

    return db.query(
        models.LeaveRequest
    ).all()

def approve_leave(db: Session, leave_id: int):

    leave = db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.id == leave_id
    ).first()

    if leave:
        leave.status = "Approved"
        db.commit()

    return leave


def reject_leave(db: Session, leave_id: int):

    leave = db.query(
        models.LeaveRequest
    ).filter(
        models.LeaveRequest.id == leave_id
    ).first()

    if leave:
        leave.status = "Rejected"
        db.commit()

    return leave