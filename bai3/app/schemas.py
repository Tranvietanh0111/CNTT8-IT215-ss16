import datetime
from typing import List
from pydantic import BaseModel


class CourseResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime.datetime

    class Config:
        from_attributes = True


class StudentCoursesResponse(BaseModel):
    student_id: int
    full_name: str
    courses: List[CourseResponse] = []

    class Config:
        from_attributes = True
