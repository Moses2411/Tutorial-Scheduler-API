from enum import Enum
from .database import Base
from sqlalchemy import Column, ForeignKey, Integer, String, Time
from sqlalchemy.orm import relationship

class student_course(Base):
    __tablename__ = 'student_course'
    student_id = Column(Integer, ForeignKey('students.id'), primary_key=True)
    course_id = Column(Integer, ForeignKey('courses.id'), primary_key=True)

class User(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    regNo = Column(String, unique=True, index=True)
    email = Column(String, index=True)
    password = Column(String)
    schedules = relationship("Schedule", back_populates="students")
    courses = relationship('Course', secondary='student_course', back_populates='students')
    

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True)
    course_code = Column(String, index=True)
    course_title = Column(String)
    schedules = relationship("Schedule", back_populates="courses")
    students = relationship('User', secondary='student_course', back_populates='courses')
    

class Schedule(Base):
    __tablename__ = 'schedules'

    id = Column(Integer, primary_key = True, index = True)
    student_id = Column(Integer, ForeignKey('students.id'))
    course_id = Column(Integer, ForeignKey('courses.id'))
    time = Column(Time, nullable=False)
    day = Column(String)

    students = relationship('User', back_populates='schedules')
    courses = relationship('Course', back_populates='schedules')

class Weekday(str, Enum):
    monday = "Monday"
    tuesday  = 'Tuesday'
    wednesday = 'Wednesday'
    thurday = 'Thursday'
    friday = 'Friday'
    saturday = 'Saturday'