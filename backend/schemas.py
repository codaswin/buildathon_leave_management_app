from pydantic import BaseModel
from datetime import date


class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    role: str


class LeaveCreate(BaseModel):
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: str


class LeaveResponse(BaseModel):
    id: int
    employee_id: int
    leave_type: str
    status: str

    class Config:
        from_attributes = True
