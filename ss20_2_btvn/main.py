from fastapi import FastAPI

from database import Base
from database import engine

# Import models để SQLAlchemy nhận diện bảng
from models.classroom import Classroom
from models.student import Student
from models.user import User
from models.user_profile import UserProfile
from models.course import Course
from models.enrollment import Enrollment

from routers.student_router import router as student_router

from exceptions import register_exception_handlers


app = FastAPI(
    title="Student Management API",
    version="1.0.0",
    description="FastAPI + SQLAlchemy + MySQL"
)

Base.metadata.create_all(bind=engine)


app.include_router(student_router)


register_exception_handlers(app)


@app.get("/")
def home():
    return {
        "message": "Student Management API is running."
    }