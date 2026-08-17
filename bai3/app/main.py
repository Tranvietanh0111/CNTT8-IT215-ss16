from fastapi import FastAPI
from app.schemas import (
    EnrollmentCreate,
    EnrollmentResponse,
    StudentCoursesResponse,
)

app = FastAPI()


@app.post("/enrollments", response_model=EnrollmentResponse, status_code=201)
def create_enrollment(payload: EnrollmentCreate):
    pass


@app.get("/students/{student_id}/courses", response_model=StudentCoursesResponse)
def get_student_courses(student_id: int):
    pass
