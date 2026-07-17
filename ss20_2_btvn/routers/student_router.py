from datetime import datetime

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Request
from sqlalchemy.orm import Session

from database import get_db
from schemas.response_schema import ApiResponse
from schemas.student_schema import StudentCreate
from schemas.student_schema import StudentUpdate

from services.student_service import (
    create_student,
    get_student_by_id,
    get_students,
    update_student
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("", response_model=ApiResponse)
def get_all_students(
    request: Request,
    keyword: str = None,
    class_id: int = None,
    db: Session = Depends(get_db)
):

    students = get_students(db, keyword, class_id)

    return {
        "statusCode": 200,
        "message": "Get student list successfully.",
        "data": students,
        "error": None,
        "timestamp": datetime.utcnow(),
        "path": str(request.url.path)
    }


@router.get("/{student_id}", response_model=ApiResponse)
def get_student(
    student_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    student = get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return {
        "statusCode": 200,
        "message": "Get student successfully.",
        "data": student,
        "error": None,
        "timestamp": datetime.utcnow(),
        "path": str(request.url.path)
    }


@router.post("", response_model=ApiResponse, status_code=201)
def add_student(
    student: StudentCreate,
    request: Request,
    db: Session = Depends(get_db)
):

    try:

        result = create_student(
            db=db,
            student=student
        )

        return {
            "statusCode": 201,
            "message": "Create student successfully.",
            "data": result,
            "error": None,
            "timestamp": datetime.utcnow(),
            "path": str(request.url.path)
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.put("/{student_id}", response_model=ApiResponse)
def edit_student(
    student_id: int,
    student: StudentUpdate,
    request: Request,
    db: Session = Depends(get_db)
):

    try:

        result = update_student(
            db=db,
            student_id=student_id,
            data=student
        )

        return {
            "statusCode": 200,
            "message": "Update student successfully.",
            "data": result,
            "error": None,
            "timestamp": datetime.utcnow(),
            "path": str(request.url.path)
        }

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )