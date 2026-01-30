from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Attendance(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    work_date: Optional[datetime.date]=None
    check_in: Optional[datetime.time]=None
    check_out: Optional[datetime.time]=None
    status: Optional[Any]=None


class ReadAttendance(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    work_date: Optional[datetime.date]=None
    check_in: Optional[datetime.time]=None
    check_out: Optional[datetime.time]=None
    status: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    emp_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    dob: Optional[datetime.date]=None
    gender: Optional[Any]=None
    join_date: Optional[datetime.date]=None
    status: Optional[Any]=None


class ReadEmployees(BaseModel):
    emp_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    dob: Optional[datetime.date]=None
    gender: Optional[Any]=None
    join_date: Optional[datetime.date]=None
    status: Optional[Any]=None
    class Config:
        from_attributes = True


class Departments(BaseModel):
    dept_name: str


class ReadDepartments(BaseModel):
    dept_name: str
    class Config:
        from_attributes = True


class Designations(BaseModel):
    title: str
    level: Optional[str]=None


class ReadDesignations(BaseModel):
    title: str
    level: Optional[str]=None
    class Config:
        from_attributes = True


class EmployeeJob(BaseModel):
    emp_id: int
    dept_id: Optional[Union[int, float]]=None
    designation_id: Optional[Union[int, float]]=None
    salary: Optional[Any]=None


class ReadEmployeeJob(BaseModel):
    emp_id: int
    dept_id: Optional[Union[int, float]]=None
    designation_id: Optional[Union[int, float]]=None
    salary: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaveRequests(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    leave_type_id: Optional[Union[int, float]]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[Any]=None
    applied_on: Optional[datetime.date]=None


class ReadLeaveRequests(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    leave_type_id: Optional[Union[int, float]]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    status: Optional[Any]=None
    applied_on: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class LeaveTypes(BaseModel):
    leave_name: Optional[str]=None
    max_days: Optional[Union[int, float]]=None


class ReadLeaveTypes(BaseModel):
    leave_name: Optional[str]=None
    max_days: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Payroll(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    month: Optional[str]=None
    basic_salary: Optional[Any]=None
    allowances: Optional[Any]=None
    deductions: Optional[Any]=None
    net_salary: Optional[Any]=None
    generated_on: Optional[datetime.date]=None


class ReadPayroll(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    month: Optional[str]=None
    basic_salary: Optional[Any]=None
    allowances: Optional[Any]=None
    deductions: Optional[Any]=None
    net_salary: Optional[Any]=None
    generated_on: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class PerformanceReviews(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    review_period: Optional[str]=None
    rating: Optional[Union[int, float]]=None
    comments: Optional[str]=None


class ReadPerformanceReviews(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    review_period: Optional[str]=None
    rating: Optional[Union[int, float]]=None
    comments: Optional[str]=None
    class Config:
        from_attributes = True


class Roles(BaseModel):
    role_name: Optional[str]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    username: Optional[str]=None
    password: Optional[str]=None
    role_id: Optional[Union[int, float]]=None


class ReadUsers(BaseModel):
    emp_id: Optional[Union[int, float]]=None
    username: Optional[str]=None
    password: Optional[str]=None
    role_id: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PutRolesRoleId(BaseModel):
    role_id: Any = Field(...)
    role_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaveRequests(BaseModel):
    emp_id: Optional[Any]=None
    leave_type_id: Optional[Any]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    applied_on: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLeaveTypes(BaseModel):
    leave_name: Optional[str]=None
    max_days: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLeaveTypesLeaveTypeId(BaseModel):
    leave_type_id: Any = Field(...)
    leave_name: Optional[str]=None
    max_days: Optional[Any]=None

    class Config:
        from_attributes = True



class PutEmployeeJobEmpId(BaseModel):
    emp_id: Any = Field(...)
    dept_id: Optional[Any]=None
    designation_id: Optional[Any]=None
    salary: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendance(BaseModel):
    emp_id: Optional[Any]=None
    work_date: Optional[Any]=None
    check_in: Optional[Any]=None
    check_out: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostDesignations(BaseModel):
    title: str = Field(..., max_length=100)
    level: Optional[str]=None

    class Config:
        from_attributes = True



class PutDepartmentsDeptId(BaseModel):
    dept_id: Any = Field(...)
    dept_name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutPayrollPayrollId(BaseModel):
    payroll_id: Any = Field(...)
    emp_id: Optional[Any]=None
    month: Optional[str]=None
    basic_salary: Optional[str]=None
    allowances: Optional[str]=None
    deductions: Optional[str]=None
    net_salary: Optional[str]=None
    generated_on: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayroll(BaseModel):
    emp_id: Optional[Any]=None
    month: Optional[str]=None
    basic_salary: Optional[str]=None
    allowances: Optional[str]=None
    deductions: Optional[str]=None
    net_salary: Optional[str]=None
    generated_on: Optional[Any]=None

    class Config:
        from_attributes = True



class PutAttendanceAttendanceId(BaseModel):
    attendance_id: Any = Field(...)
    emp_id: Optional[Any]=None
    work_date: Optional[Any]=None
    check_in: Optional[Any]=None
    check_out: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesEmpId(BaseModel):
    emp_id: Any = Field(...)
    emp_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    dob: Optional[Any]=None
    gender: Optional[str]=None
    join_date: Optional[Any]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    dept_name: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutLeaveRequestsLeaveId(BaseModel):
    leave_id: Any = Field(...)
    emp_id: Optional[Any]=None
    leave_type_id: Optional[Any]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    status: Optional[str]=None
    applied_on: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPerformanceReviewsReviewId(BaseModel):
    review_id: Any = Field(...)
    emp_id: Optional[Any]=None
    review_period: Optional[str]=None
    rating: Optional[Any]=None
    comments: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployeeJob(BaseModel):
    emp_id: Any = Field(...)
    dept_id: Optional[Any]=None
    designation_id: Optional[Any]=None
    salary: Optional[str]=None

    class Config:
        from_attributes = True



class PostPerformanceReviews(BaseModel):
    emp_id: Optional[Any]=None
    review_period: Optional[str]=None
    rating: Optional[Any]=None
    comments: Optional[str]=None

    class Config:
        from_attributes = True



class PutDesignationsDesignationId(BaseModel):
    designation_id: Any = Field(...)
    title: str = Field(..., max_length=100)
    level: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    emp_id: Optional[Any]=None
    username: str = Field(..., max_length=50)

    @field_validator('username')
    def validate_username(cls, value: Optional[str]):
        if value is None:
            if False:
                return value
            else:
                raise ValueError("Field 'username' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9][a-zA-Z0-9_-]{1,18}[a-zA-Z0-9]$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'username' does not match regex pattern")
        return value
    password: str = Field(..., max_length=255)

    @field_validator('password')
    def validate_password(cls, value: Optional[str]):
        if value is None:
            if False:
                return value
            else:
                raise ValueError("Field 'password' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9!@#$%^&*()_+=\-\[\]{}|;:'",.<>/?]{8,64}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'password' does not match regex pattern")
        return value
    role_id: Optional[Any]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    emp_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    dob: Optional[str]=None
    gender: Optional[str]=None
    join_date: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Any = Field(...)
    emp_id: Optional[Any]=None
    username: Optional[str]=None
    password: str = Field(..., max_length=255)

    @field_validator('password')
    def validate_password(cls, value: Optional[str]):
        if value is None:
            if False:
                return value
            else:
                raise ValueError("Field 'password' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9!@#$%^&*()_+=-]{8,64}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'password' does not match regex pattern")
        return value
    role_id: Optional[Any]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDepartmentsDeptIdQueryParams(BaseModel):
    """Query parameter validation for get_departments_dept_id"""
    dept_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetLeaveTypesLeaveTypeIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_types_leave_type_id"""
    leave_type_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetAttendanceAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_attendance_id"""
    attendance_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetEmployeesEmpIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_emp_id"""
    emp_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetDesignationsDesignationIdQueryParams(BaseModel):
    """Query parameter validation for get_designations_designation_id"""
    designation_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetRolesRoleIdQueryParams(BaseModel):
    """Query parameter validation for get_roles_role_id"""
    role_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetPerformanceReviewsReviewIdQueryParams(BaseModel):
    """Query parameter validation for get_performance_reviews_review_id"""
    review_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetPayrollPayrollIdQueryParams(BaseModel):
    """Query parameter validation for get_payroll_payroll_id"""
    payroll_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetEmployeeJobEmpIdQueryParams(BaseModel):
    """Query parameter validation for get_employee_job_emp_id"""
    emp_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetLeaveRequestsLeaveIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_requests_leave_id"""
    leave_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteLeaveTypesLeaveTypeIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_types_leave_type_id"""
    leave_type_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteAttendanceAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_attendance_id"""
    attendance_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteDesignationsDesignationIdQueryParams(BaseModel):
    """Query parameter validation for delete_designations_designation_id"""
    designation_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteEmployeesEmpIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_emp_id"""
    emp_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteRolesRoleIdQueryParams(BaseModel):
    """Query parameter validation for delete_roles_role_id"""
    role_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeletePayrollPayrollIdQueryParams(BaseModel):
    """Query parameter validation for delete_payroll_payroll_id"""
    payroll_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteEmployeeJobEmpIdQueryParams(BaseModel):
    """Query parameter validation for delete_employee_job_emp_id"""
    emp_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteLeaveRequestsLeaveIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_requests_leave_id"""
    leave_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeletePerformanceReviewsReviewIdQueryParams(BaseModel):
    """Query parameter validation for delete_performance_reviews_review_id"""
    review_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteDepartmentsDeptIdQueryParams(BaseModel):
    """Query parameter validation for delete_departments_dept_id"""
    dept_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
