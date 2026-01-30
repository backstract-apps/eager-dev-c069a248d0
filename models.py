from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Attendance(Base):
    __tablename__ = 'attendance'
    attendance_id = Column(Integer, primary_key=True, autoincrement=True )
    emp_id = Column(Integer, primary_key=False )
    work_date = Column(Date, primary_key=False, autoincrement=True )
    check_in = Column(DateTime, primary_key=False, autoincrement=True )
    check_out = Column(DateTime, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )


class Employees(Base):
    __tablename__ = 'employees'
    emp_id = Column(Integer, primary_key=True, autoincrement=True )
    emp_code = Column(String, primary_key=False, autoincrement=True )
    first_name = Column(String, primary_key=False, autoincrement=True )
    last_name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    phone = Column(String, primary_key=False, autoincrement=True )
    dob = Column(Date, primary_key=False, autoincrement=True )
    gender = Column(String, primary_key=False, autoincrement=True )
    join_date = Column(Date, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )


class Departments(Base):
    __tablename__ = 'departments'
    dept_id = Column(Integer, primary_key=True, autoincrement=True )
    dept_name = Column(String, primary_key=False, autoincrement=True )


class Designations(Base):
    __tablename__ = 'designations'
    designation_id = Column(Integer, primary_key=True, autoincrement=True )
    title = Column(String, primary_key=False, autoincrement=True )
    level = Column(String, primary_key=False, autoincrement=True )


class EmployeeJob(Base):
    __tablename__ = 'employee_job'
    emp_id = Column(Integer, primary_key=True )
    dept_id = Column(Integer, primary_key=False )
    designation_id = Column(Integer, primary_key=False )
    salary = Column(String, primary_key=False, autoincrement=True )


class LeaveRequests(Base):
    __tablename__ = 'leave_requests'
    leave_id = Column(Integer, primary_key=True, autoincrement=True )
    emp_id = Column(Integer, primary_key=False )
    leave_type_id = Column(Integer, primary_key=False )
    start_date = Column(Date, primary_key=False, autoincrement=True )
    end_date = Column(Date, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )
    applied_on = Column(Date, primary_key=False, autoincrement=True )


class LeaveTypes(Base):
    __tablename__ = 'leave_types'
    leave_type_id = Column(Integer, primary_key=True, autoincrement=True )
    leave_name = Column(String, primary_key=False, autoincrement=True )
    max_days = Column(Integer, primary_key=False )


class Payroll(Base):
    __tablename__ = 'payroll'
    payroll_id = Column(Integer, primary_key=True, autoincrement=True )
    emp_id = Column(Integer, primary_key=False )
    month = Column(String, primary_key=False, autoincrement=True )
    basic_salary = Column(String, primary_key=False, autoincrement=True )
    allowances = Column(String, primary_key=False, autoincrement=True )
    deductions = Column(String, primary_key=False, autoincrement=True )
    net_salary = Column(String, primary_key=False, autoincrement=True )
    generated_on = Column(Date, primary_key=False, autoincrement=True )


class PerformanceReviews(Base):
    __tablename__ = 'performance_reviews'
    review_id = Column(Integer, primary_key=True, autoincrement=True )
    emp_id = Column(Integer, primary_key=False )
    review_period = Column(String, primary_key=False, autoincrement=True )
    rating = Column(Integer, primary_key=False )
    comments = Column(Text, primary_key=False, autoincrement=True )


class Roles(Base):
    __tablename__ = 'roles'
    role_id = Column(Integer, primary_key=True, autoincrement=True )
    role_name = Column(String, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    emp_id = Column(Integer, primary_key=False )
    username = Column(String, primary_key=False, autoincrement=True )
    password = Column(String, primary_key=False, autoincrement=True )
    role_id = Column(Integer, primary_key=False )


