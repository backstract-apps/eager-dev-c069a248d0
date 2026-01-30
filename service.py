from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            pass

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                pass

        raise HTTPException(
            status_code=422,
            detail=f"Improper format in datetime: {date_string}. Expected YYYY-MM-DD or DD-MM-YYYY",
        )


async def get_departments(request: Request, db: Session):

    query = db.query(models.Departments)

    departments_all = query.all()
    departments_all = (
        [new_data.to_dict() for new_data in departments_all]
        if departments_all
        else departments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_all": departments_all},
    }
    return res


async def get_leave_types(request: Request, db: Session):

    query = db.query(models.LeaveTypes)

    leave_types_all = query.all()
    leave_types_all = (
        [new_data.to_dict() for new_data in leave_types_all]
        if leave_types_all
        else leave_types_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_all": leave_types_all},
    }
    return res


async def get_attendance(request: Request, db: Session):

    query = db.query(models.Attendance)

    attendance_all = query.all()
    attendance_all = (
        [new_data.to_dict() for new_data in attendance_all]
        if attendance_all
        else attendance_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_all": attendance_all},
    }
    return res


async def get_employees(request: Request, db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def get_designations(request: Request, db: Session):

    query = db.query(models.Designations)

    designations_all = query.all()
    designations_all = (
        [new_data.to_dict() for new_data in designations_all]
        if designations_all
        else designations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designations_all": designations_all},
    }
    return res


async def get_performance_reviews(request: Request, db: Session):

    query = db.query(models.PerformanceReviews)

    performance_reviews_all = query.all()
    performance_reviews_all = (
        [new_data.to_dict() for new_data in performance_reviews_all]
        if performance_reviews_all
        else performance_reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_reviews_all": performance_reviews_all},
    }
    return res


async def get_roles(request: Request, db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def get_departments_dept_id(
    request: Request, db: Session, dept_id: Union[int, float]
):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.dept_id == dept_id))

    departments_one = query.first()

    departments_one = (
        (
            departments_one.to_dict()
            if hasattr(departments_one, "to_dict")
            else vars(departments_one)
        )
        if departments_one
        else departments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_one": departments_one},
    }
    return res


async def get_employee_job(request: Request, db: Session):

    query = db.query(models.EmployeeJob)

    employee_job_all = query.all()
    employee_job_all = (
        [new_data.to_dict() for new_data in employee_job_all]
        if employee_job_all
        else employee_job_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employee_job_all": employee_job_all},
    }
    return res


async def get_leave_requests(request: Request, db: Session):

    query = db.query(models.LeaveRequests)

    leave_requests_all = query.all()
    leave_requests_all = (
        [new_data.to_dict() for new_data in leave_requests_all]
        if leave_requests_all
        else leave_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_all": leave_requests_all},
    }
    return res


async def get_payroll(request: Request, db: Session):

    query = db.query(models.Payroll)

    payroll_all = query.all()
    payroll_all = (
        [new_data.to_dict() for new_data in payroll_all] if payroll_all else payroll_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_all": payroll_all},
    }
    return res


async def get_leave_types_leave_type_id(
    request: Request, db: Session, leave_type_id: Union[int, float]
):

    query = db.query(models.LeaveTypes)
    query = query.filter(and_(models.LeaveTypes.leave_type_id == leave_type_id))

    leave_types_one = query.first()

    leave_types_one = (
        (
            leave_types_one.to_dict()
            if hasattr(leave_types_one, "to_dict")
            else vars(leave_types_one)
        )
        if leave_types_one
        else leave_types_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_one": leave_types_one},
    }
    return res


async def get_attendance_attendance_id(
    request: Request, db: Session, attendance_id: Union[int, float]
):

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.attendance_id == attendance_id))

    attendance_one = query.first()

    attendance_one = (
        (
            attendance_one.to_dict()
            if hasattr(attendance_one, "to_dict")
            else vars(attendance_one)
        )
        if attendance_one
        else attendance_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_one": attendance_one},
    }
    return res


async def get_employees_emp_id(
    request: Request, db: Session, emp_id: Union[int, float]
):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.emp_id == emp_id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def get_designations_designation_id(
    request: Request, db: Session, designation_id: Union[int, float]
):

    query = db.query(models.Designations)
    query = query.filter(and_(models.Designations.designation_id == designation_id))

    designations_one = query.first()

    designations_one = (
        (
            designations_one.to_dict()
            if hasattr(designations_one, "to_dict")
            else vars(designations_one)
        )
        if designations_one
        else designations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designations_one": designations_one},
    }
    return res


async def get_roles_role_id(request: Request, db: Session, role_id: Union[int, float]):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.role_id == role_id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def get_performance_reviews_review_id(
    request: Request, db: Session, review_id: Union[int, float]
):

    query = db.query(models.PerformanceReviews)
    query = query.filter(and_(models.PerformanceReviews.review_id == review_id))

    performance_reviews_one = query.first()

    performance_reviews_one = (
        (
            performance_reviews_one.to_dict()
            if hasattr(performance_reviews_one, "to_dict")
            else vars(performance_reviews_one)
        )
        if performance_reviews_one
        else performance_reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_reviews_one": performance_reviews_one},
    }
    return res


async def get_payroll_payroll_id(
    request: Request, db: Session, payroll_id: Union[int, float]
):

    query = db.query(models.Payroll)
    query = query.filter(and_(models.Payroll.payroll_id == payroll_id))

    payroll_one = query.first()

    payroll_one = (
        (
            payroll_one.to_dict()
            if hasattr(payroll_one, "to_dict")
            else vars(payroll_one)
        )
        if payroll_one
        else payroll_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_one": payroll_one},
    }
    return res


async def put_roles_role_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRolesRoleId,
):
    role_id: Union[int, float] = raw_data.role_id
    role_name: str = raw_data.role_name

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.role_id == role_id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {"role_id": role_id, "role_name": role_name}.items():
            setattr(roles_edited_record, key, value)

        db.commit()

        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def get_employee_job_emp_id(
    request: Request, db: Session, emp_id: Union[int, float]
):

    query = db.query(models.EmployeeJob)
    query = query.filter(and_(models.EmployeeJob.emp_id == emp_id))

    employee_job_one = query.first()

    employee_job_one = (
        (
            employee_job_one.to_dict()
            if hasattr(employee_job_one, "to_dict")
            else vars(employee_job_one)
        )
        if employee_job_one
        else employee_job_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employee_job_one": employee_job_one},
    }
    return res


async def post_leave_requests(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaveRequests,
):
    emp_id: Union[int, float] = raw_data.emp_id
    leave_type_id: Union[int, float] = raw_data.leave_type_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    end_date: datetime.date = convert_to_datetime(raw_data.end_date)
    status: str = raw_data.status
    applied_on: datetime.date = raw_data.applied_on

    record_to_be_added = {
        "emp_id": emp_id,
        "status": status,
        "end_date": end_date,
        "applied_on": applied_on,
        "start_date": start_date,
        "leave_type_id": leave_type_id,
    }
    new_leave_requests = models.LeaveRequests(**record_to_be_added)
    db.add(new_leave_requests)
    db.commit()
    db.refresh(new_leave_requests)
    leave_requests_inserted_record = new_leave_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_inserted_record": leave_requests_inserted_record},
    }
    return res


async def get_leave_requests_leave_id(
    request: Request, db: Session, leave_id: Union[int, float]
):

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.leave_id == leave_id))

    leave_requests_one = query.first()

    leave_requests_one = (
        (
            leave_requests_one.to_dict()
            if hasattr(leave_requests_one, "to_dict")
            else vars(leave_requests_one)
        )
        if leave_requests_one
        else leave_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_one": leave_requests_one},
    }
    return res


async def post_leave_types(
    request: Request,
    db: Session,
    raw_data: schemas.PostLeaveTypes,
):
    leave_name: str = raw_data.leave_name
    max_days: Union[int, float] = raw_data.max_days

    record_to_be_added = {"max_days": max_days, "leave_name": leave_name}
    new_leave_types = models.LeaveTypes(**record_to_be_added)
    db.add(new_leave_types)
    db.commit()
    db.refresh(new_leave_types)
    leave_types_inserted_record = new_leave_types.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_inserted_record": leave_types_inserted_record},
    }
    return res


async def put_leave_types_leave_type_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaveTypesLeaveTypeId,
):
    leave_type_id: Union[int, float] = raw_data.leave_type_id
    leave_name: str = raw_data.leave_name
    max_days: Union[int, float] = raw_data.max_days

    query = db.query(models.LeaveTypes)
    query = query.filter(and_(models.LeaveTypes.leave_type_id == leave_type_id))
    leave_types_edited_record = query.first()

    if leave_types_edited_record:
        for key, value in {
            "max_days": max_days,
            "leave_name": leave_name,
            "leave_type_id": leave_type_id,
        }.items():
            setattr(leave_types_edited_record, key, value)

        db.commit()

        db.refresh(leave_types_edited_record)

        leave_types_edited_record = (
            leave_types_edited_record.to_dict()
            if hasattr(leave_types_edited_record, "to_dict")
            else vars(leave_types_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_edited_record": leave_types_edited_record},
    }
    return res


async def put_employee_job_emp_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEmployeeJobEmpId,
):
    emp_id: Union[int, float] = raw_data.emp_id
    dept_id: Union[int, float] = raw_data.dept_id
    designation_id: Union[int, float] = raw_data.designation_id
    salary: str = raw_data.salary

    query = db.query(models.EmployeeJob)
    query = query.filter(and_(models.EmployeeJob.emp_id == emp_id))
    employee_job_edited_record = query.first()

    if employee_job_edited_record:
        for key, value in {
            "emp_id": emp_id,
            "salary": salary,
            "dept_id": dept_id,
            "designation_id": designation_id,
        }.items():
            setattr(employee_job_edited_record, key, value)

        db.commit()

        db.refresh(employee_job_edited_record)

        employee_job_edited_record = (
            employee_job_edited_record.to_dict()
            if hasattr(employee_job_edited_record, "to_dict")
            else vars(employee_job_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employee_job_edited_record": employee_job_edited_record},
    }
    return res


async def post_attendance(
    request: Request,
    db: Session,
    raw_data: schemas.PostAttendance,
):
    emp_id: Union[int, float] = raw_data.emp_id
    work_date: datetime.date = convert_to_datetime(raw_data.work_date)
    check_in: datetime.time = raw_data.check_in
    check_out: datetime.time = raw_data.check_out
    status: str = raw_data.status

    record_to_be_added = {
        "emp_id": emp_id,
        "status": status,
        "check_in": check_in,
        "check_out": check_out,
        "work_date": work_date,
    }
    new_attendance = models.Attendance(**record_to_be_added)
    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)
    attendance_inserted_record = new_attendance.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_inserted_record": attendance_inserted_record},
    }
    return res


async def post_designations(
    request: Request,
    db: Session,
    raw_data: schemas.PostDesignations,
):
    title: str = raw_data.title
    level: str = raw_data.level

    record_to_be_added = {"level": level, "title": title}
    new_designations = models.Designations(**record_to_be_added)
    db.add(new_designations)
    db.commit()
    db.refresh(new_designations)
    designations_inserted_record = new_designations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designations_inserted_record": designations_inserted_record},
    }
    return res


async def put_departments_dept_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDepartmentsDeptId,
):
    dept_id: Union[int, float] = raw_data.dept_id
    dept_name: str = raw_data.dept_name

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.dept_id == dept_id))
    departments_edited_record = query.first()

    if departments_edited_record:
        for key, value in {"dept_id": dept_id, "dept_name": dept_name}.items():
            setattr(departments_edited_record, key, value)

        db.commit()

        db.refresh(departments_edited_record)

        departments_edited_record = (
            departments_edited_record.to_dict()
            if hasattr(departments_edited_record, "to_dict")
            else vars(departments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_edited_record": departments_edited_record},
    }
    return res


async def put_payroll_payroll_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPayrollPayrollId,
):
    payroll_id: Union[int, float] = raw_data.payroll_id
    emp_id: Union[int, float] = raw_data.emp_id
    month: str = raw_data.month
    basic_salary: str = raw_data.basic_salary
    allowances: str = raw_data.allowances
    deductions: str = raw_data.deductions
    net_salary: str = raw_data.net_salary
    generated_on: datetime.date = raw_data.generated_on

    query = db.query(models.Payroll)
    query = query.filter(and_(models.Payroll.payroll_id == payroll_id))
    payroll_edited_record = query.first()

    if payroll_edited_record:
        for key, value in {
            "month": month,
            "emp_id": emp_id,
            "allowances": allowances,
            "deductions": deductions,
            "net_salary": net_salary,
            "payroll_id": payroll_id,
            "basic_salary": basic_salary,
            "generated_on": generated_on,
        }.items():
            setattr(payroll_edited_record, key, value)

        db.commit()

        db.refresh(payroll_edited_record)

        payroll_edited_record = (
            payroll_edited_record.to_dict()
            if hasattr(payroll_edited_record, "to_dict")
            else vars(payroll_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_edited_record": payroll_edited_record},
    }
    return res


async def post_roles(
    request: Request,
    db: Session,
    raw_data: schemas.PostRoles,
):
    role_name: str = raw_data.role_name

    record_to_be_added = {"role_name": role_name}
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def post_payroll(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayroll,
):
    emp_id: Union[int, float] = raw_data.emp_id
    month: str = raw_data.month
    basic_salary: str = raw_data.basic_salary
    allowances: str = raw_data.allowances
    deductions: str = raw_data.deductions
    net_salary: str = raw_data.net_salary
    generated_on: datetime.date = raw_data.generated_on

    record_to_be_added = {
        "month": month,
        "emp_id": emp_id,
        "allowances": allowances,
        "deductions": deductions,
        "net_salary": net_salary,
        "basic_salary": basic_salary,
        "generated_on": generated_on,
    }
    new_payroll = models.Payroll(**record_to_be_added)
    db.add(new_payroll)
    db.commit()
    db.refresh(new_payroll)
    payroll_inserted_record = new_payroll.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_inserted_record": payroll_inserted_record},
    }
    return res


async def put_attendance_attendance_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAttendanceAttendanceId,
):
    attendance_id: Union[int, float] = raw_data.attendance_id
    emp_id: Union[int, float] = raw_data.emp_id
    work_date: datetime.date = convert_to_datetime(raw_data.work_date)
    check_in: datetime.time = raw_data.check_in
    check_out: datetime.time = raw_data.check_out
    status: str = raw_data.status

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.attendance_id == attendance_id))
    attendance_edited_record = query.first()

    if attendance_edited_record:
        for key, value in {
            "emp_id": emp_id,
            "status": status,
            "check_in": check_in,
            "check_out": check_out,
            "work_date": work_date,
            "attendance_id": attendance_id,
        }.items():
            setattr(attendance_edited_record, key, value)

        db.commit()

        db.refresh(attendance_edited_record)

        attendance_edited_record = (
            attendance_edited_record.to_dict()
            if hasattr(attendance_edited_record, "to_dict")
            else vars(attendance_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_edited_record": attendance_edited_record},
    }
    return res


async def put_employees_emp_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutEmployeesEmpId,
):
    emp_id: Union[int, float] = raw_data.emp_id
    emp_code: str = raw_data.emp_code
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    dob: datetime.date = raw_data.dob
    gender: str = raw_data.gender
    join_date: datetime.date = convert_to_datetime(raw_data.join_date)
    status: str = raw_data.status

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.emp_id == emp_id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "dob": dob,
            "email": email,
            "phone": phone,
            "emp_id": emp_id,
            "gender": gender,
            "status": status,
            "emp_code": emp_code,
            "join_date": join_date,
            "last_name": last_name,
            "first_name": first_name,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()

        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def post_departments(
    request: Request,
    db: Session,
    raw_data: schemas.PostDepartments,
):
    dept_name: str = raw_data.dept_name

    record_to_be_added = {"dept_name": dept_name}
    new_departments = models.Departments(**record_to_be_added)
    db.add(new_departments)
    db.commit()
    db.refresh(new_departments)
    departments_inserted_record = new_departments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_inserted_record": departments_inserted_record},
    }
    return res


async def put_leave_requests_leave_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLeaveRequestsLeaveId,
):
    leave_id: Union[int, float] = raw_data.leave_id
    emp_id: Union[int, float] = raw_data.emp_id
    leave_type_id: Union[int, float] = raw_data.leave_type_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    end_date: datetime.date = convert_to_datetime(raw_data.end_date)
    status: str = raw_data.status
    applied_on: datetime.date = raw_data.applied_on

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.leave_id == leave_id))
    leave_requests_edited_record = query.first()

    if leave_requests_edited_record:
        for key, value in {
            "emp_id": emp_id,
            "status": status,
            "end_date": end_date,
            "leave_id": leave_id,
            "applied_on": applied_on,
            "start_date": start_date,
            "leave_type_id": leave_type_id,
        }.items():
            setattr(leave_requests_edited_record, key, value)

        db.commit()

        db.refresh(leave_requests_edited_record)

        leave_requests_edited_record = (
            leave_requests_edited_record.to_dict()
            if hasattr(leave_requests_edited_record, "to_dict")
            else vars(leave_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_edited_record": leave_requests_edited_record},
    }
    return res


async def delete_leave_types_leave_type_id(
    request: Request, db: Session, leave_type_id: Union[int, float]
):

    query = db.query(models.LeaveTypes)
    query = query.filter(and_(models.LeaveTypes.leave_type_id == leave_type_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leave_types_deleted = record_to_delete.to_dict()
    else:
        leave_types_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_deleted": leave_types_deleted},
    }
    return res


async def put_performance_reviews_review_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPerformanceReviewsReviewId,
):
    review_id: Union[int, float] = raw_data.review_id
    emp_id: Union[int, float] = raw_data.emp_id
    review_period: str = raw_data.review_period
    rating: Union[int, float] = raw_data.rating
    comments: str = raw_data.comments

    query = db.query(models.PerformanceReviews)
    query = query.filter(and_(models.PerformanceReviews.review_id == review_id))
    performance_reviews_edited_record = query.first()

    if performance_reviews_edited_record:
        for key, value in {
            "emp_id": emp_id,
            "rating": rating,
            "comments": comments,
            "review_id": review_id,
            "review_period": review_period,
        }.items():
            setattr(performance_reviews_edited_record, key, value)

        db.commit()

        db.refresh(performance_reviews_edited_record)

        performance_reviews_edited_record = (
            performance_reviews_edited_record.to_dict()
            if hasattr(performance_reviews_edited_record, "to_dict")
            else vars(performance_reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "performance_reviews_edited_record": performance_reviews_edited_record
        },
    }
    return res


async def delete_attendance_attendance_id(
    request: Request, db: Session, attendance_id: Union[int, float]
):

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.attendance_id == attendance_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_deleted = record_to_delete.to_dict()
    else:
        attendance_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_deleted": attendance_deleted},
    }
    return res


async def delete_designations_designation_id(
    request: Request, db: Session, designation_id: Union[int, float]
):

    query = db.query(models.Designations)
    query = query.filter(and_(models.Designations.designation_id == designation_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        designations_deleted = record_to_delete.to_dict()
    else:
        designations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designations_deleted": designations_deleted},
    }
    return res


async def delete_employees_emp_id(
    request: Request, db: Session, emp_id: Union[int, float]
):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.emp_id == emp_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res


async def delete_roles_role_id(
    request: Request, db: Session, role_id: Union[int, float]
):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.role_id == role_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def post_employee_job(
    request: Request,
    db: Session,
    raw_data: schemas.PostEmployeeJob,
):
    emp_id: Union[int, float] = raw_data.emp_id
    dept_id: Union[int, float] = raw_data.dept_id
    designation_id: Union[int, float] = raw_data.designation_id
    salary: str = raw_data.salary

    record_to_be_added = {
        "emp_id": emp_id,
        "salary": salary,
        "dept_id": dept_id,
        "designation_id": designation_id,
    }
    new_employee_job = models.EmployeeJob(**record_to_be_added)
    db.add(new_employee_job)
    db.commit()
    db.refresh(new_employee_job)
    employee_job_inserted_record = new_employee_job.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employee_job_inserted_record": employee_job_inserted_record},
    }
    return res


async def delete_payroll_payroll_id(
    request: Request, db: Session, payroll_id: Union[int, float]
):

    query = db.query(models.Payroll)
    query = query.filter(and_(models.Payroll.payroll_id == payroll_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payroll_deleted = record_to_delete.to_dict()
    else:
        payroll_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payroll_deleted": payroll_deleted},
    }
    return res


async def delete_employee_job_emp_id(
    request: Request, db: Session, emp_id: Union[int, float]
):

    query = db.query(models.EmployeeJob)
    query = query.filter(and_(models.EmployeeJob.emp_id == emp_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employee_job_deleted = record_to_delete.to_dict()
    else:
        employee_job_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employee_job_deleted": employee_job_deleted},
    }
    return res


async def delete_leave_requests_leave_id(
    request: Request, db: Session, leave_id: Union[int, float]
):

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.leave_id == leave_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leave_requests_deleted = record_to_delete.to_dict()
    else:
        leave_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_deleted": leave_requests_deleted},
    }
    return res


async def delete_performance_reviews_review_id(
    request: Request, db: Session, review_id: Union[int, float]
):

    query = db.query(models.PerformanceReviews)
    query = query.filter(and_(models.PerformanceReviews.review_id == review_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        performance_reviews_deleted = record_to_delete.to_dict()
    else:
        performance_reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"performance_reviews_deleted": performance_reviews_deleted},
    }
    return res


async def post_performance_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostPerformanceReviews,
):
    emp_id: Union[int, float] = raw_data.emp_id
    review_period: str = raw_data.review_period
    rating: Union[int, float] = raw_data.rating
    comments: str = raw_data.comments

    record_to_be_added = {
        "emp_id": emp_id,
        "rating": rating,
        "comments": comments,
        "review_period": review_period,
    }
    new_performance_reviews = models.PerformanceReviews(**record_to_be_added)
    db.add(new_performance_reviews)
    db.commit()
    db.refresh(new_performance_reviews)
    performance_reviews_inserted_record = new_performance_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "performance_reviews_inserted_record": performance_reviews_inserted_record
        },
    }
    return res


async def put_designations_designation_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDesignationsDesignationId,
):
    designation_id: Union[int, float] = raw_data.designation_id
    title: str = raw_data.title
    level: str = raw_data.level

    query = db.query(models.Designations)
    query = query.filter(and_(models.Designations.designation_id == designation_id))
    designations_edited_record = query.first()

    if designations_edited_record:
        for key, value in {
            "level": level,
            "title": title,
            "designation_id": designation_id,
        }.items():
            setattr(designations_edited_record, key, value)

        db.commit()

        db.refresh(designations_edited_record)

        designations_edited_record = (
            designations_edited_record.to_dict()
            if hasattr(designations_edited_record, "to_dict")
            else vars(designations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"designations_edited_record": designations_edited_record},
    }
    return res


async def delete_departments_dept_id(
    request: Request, db: Session, dept_id: Union[int, float]
):

    query = db.query(models.Departments)
    query = query.filter(and_(models.Departments.dept_id == dept_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        departments_deleted = record_to_delete.to_dict()
    else:
        departments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"departments_deleted": departments_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    emp_id: Union[int, float] = raw_data.emp_id

    header_authorization: str = request.headers.get("header-authorization")
    username: str = raw_data.username

    header_authorization: str = request.headers.get("header-authorization")
    password: str = raw_data.password

    header_authorization: str = request.headers.get("header-authorization")
    role_id: Union[int, float] = raw_data.role_id

    header_authorization: str = request.headers.get("header-authorization")

    key = """sv_B_J4R6n1TbK26I9yd9MteILZfqGGV7vwLyqlZoxE="""
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    import json
    import os
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.backends import default_backend
    import base64

    if key.strip().startswith("-----BEGIN"):
        salt = os.urandom(16)
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
            backend=default_backend(),
        )
        key = base64.urlsafe_b64encode(kdf.derive(key.encode()))
    from cryptography.fernet import Fernet

    f = Fernet(key if isinstance(key, bytes) else key.encode())
    plaintext = password
    if not isinstance(plaintext, str):
        plaintext = json.dumps(plaintext)
    encrpt_password = f.encrypt(plaintext.encode()).decode("utf-8")

    record_to_be_added = {
        "emp_id": emp_id,
        "role_id": role_id,
        "password": encrpt_password,
        "username": username,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    import datetime
    import jwt

    secret_key = """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"""
    bs_jwt_payload = {
        "exp": int(
            (
                datetime.datetime.utcnow() + datetime.timedelta(seconds=100000)
            ).timestamp()
        ),
        "data": users_inserted_record,
    }

    token = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"token": token, "users_inserted_record": users_inserted_record},
    }
    return res


async def post_employees(
    request: Request,
    db: Session,
    raw_data: schemas.PostEmployees,
):
    emp_code: str = raw_data.emp_code
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone: str = raw_data.phone
    dob: str = raw_data.dob
    gender: str = raw_data.gender
    join_date: str = convert_to_datetime(raw_data.join_date)
    status: str = raw_data.status

    record_to_be_added = {
        "dob": dob,
        "email": email,
        "phone": phone,
        "gender": gender,
        "status": status,
        "emp_code": emp_code,
        "join_date": join_date,
        "last_name": last_name,
        "first_name": first_name,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def get_users(request: Request, db: Session):
    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    import jwt

    try:
        decode_token = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"token": decode_token, "users_all": users_all},
    }
    return res


async def get_users_user_id(request: Request, db: Session, user_id: Union[int, float]):
    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    import jwt

    try:
        decode_token = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"token": decode_token, "users_one": users_one},
    }
    return res


async def put_users_user_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersUserId,
):
    user_id: Union[int, float] = raw_data.user_id

    header_authorization: str = request.headers.get("header-authorization")
    emp_id: Union[int, float] = raw_data.emp_id

    header_authorization: str = request.headers.get("header-authorization")
    username: str = raw_data.username

    header_authorization: str = request.headers.get("header-authorization")
    password: str = raw_data.password

    header_authorization: str = request.headers.get("header-authorization")
    role_id: Union[int, float] = raw_data.role_id

    header_authorization: str = request.headers.get("header-authorization")

    key = """sv_B_J4R6n1TbK26I9yd9MteILZfqGGV7vwLyqlZoxE="""
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    import json
    import os
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.backends import default_backend
    import base64

    if key.strip().startswith("-----BEGIN"):
        salt = os.urandom(16)
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
            backend=default_backend(),
        )
        key = base64.urlsafe_b64encode(kdf.derive(key.encode()))
    from cryptography.fernet import Fernet

    f = Fernet(key if isinstance(key, bytes) else key.encode())
    decrpt_password = f.decrypt(str(password).encode("utf-8")).decode()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "emp_id": emp_id,
            "role_id": role_id,
            "user_id": user_id,
            "password": password,
            "username": username,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    import jwt

    try:
        token = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"token": token, "users_edited_record": users_edited_record},
    }
    return res


async def delete_users_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):
    header_authorization: str = request.headers.get("header-authorization")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    import jwt

    try:
        decode_jwt = jwt.decode(
            header_authorization,
            """eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"token": decode_jwt, "users_deleted": users_deleted},
    }
    return res
