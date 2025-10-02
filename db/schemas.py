from datetime import time
from pydantic import BaseModel,Field
from db.models import Weekday

class StudentCreate(BaseModel):
    regNo: str
    email: str
    password: str

class StudentResponse(BaseModel):
    id: int
    regNo: str
    email: str

    class Config():
        orm_mode = True

class UserDisplay(BaseModel):
    id: int
    regNo: str
    email: str
    courses: list

    class Config():
        orm_mode = True

class UserSchema(BaseModel):
    regNo: str
    
    class Config():
        orm_mode = True
  
class CourseBase(BaseModel):
    course_code: str
    course_title: str

class CourseResponse(BaseModel):
    id: int
    course_code: str
    class Config():
        orm_mode = True

class ScheduleCreate(BaseModel):
    student_id: int
    course_id: int
    day: Weekday
    time: str = Field(..., example="08:00 PM")
    class Config():
        orm_mode = True

class ScheduleResponse(BaseModel):
    id:int
    student_id: int
    course_id: int
    time: time
    day: Weekday
    class Config():
        orm_mode = True

class LoginSchema(BaseModel):
    regNo: str
    password: str

class CourseSelection(BaseModel):
    regNo: str
    course_code: str


    