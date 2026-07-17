from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_

from models.student import Student
from models.classroom import Classroom
from schemas.student_schema import StudentCreate, StudentUpdate


# ===========================
# GET ALL STUDENTS
# ===========================

def get_students(
    db: Session,
    keyword: str = None,
    class_id: int = None
):
    query = db.query(Student).options(
        joinedload(Student.classroom)
    )

    if keyword:
        query = query.filter(
            or_(
                Student.student_code.ilike(f"%{keyword}%"),
                Student.full_name.ilike(f"%{keyword}%"),
                Student.email.ilike(f"%{keyword}%")
            )
        )

    if class_id:
        query = query.filter(Student.class_id == class_id)

    return query.all()


# ===========================
# GET STUDENT DETAIL
# ===========================

def get_student_by_id(
    db: Session,
    student_id: int
):
    student = (
        db.query(Student)
        .options(joinedload(Student.classroom))
        .filter(Student.id == student_id)
        .first()
    )

    return student


# ===========================
# CREATE STUDENT
# ===========================

def create_student(
    db: Session,
    student: StudentCreate
):

    classroom = (
        db.query(Classroom)
        .filter(Classroom.id == student.class_id)
        .first()
    )

    if not classroom:
        raise ValueError("Classroom not found.")

    if classroom.status.lower() != "active":
        raise ValueError("Classroom is inactive.")

    total = (
        db.query(Student)
        .filter(Student.class_id == student.class_id)
        .count()
    )

    if total >= classroom.max_students:
        raise ValueError("Classroom is full.")

    code = (
        db.query(Student)
        .filter(Student.student_code == student.student_code)
        .first()
    )

    if code:
        raise ValueError("Student code already exists.")

    email = (
        db.query(Student)
        .filter(Student.email == student.email)
        .first()
    )

    if email:
        raise ValueError("Email already exists.")

    new_student = Student(
        student_code=student.student_code,
        full_name=student.full_name,
        email=student.email,
        age=student.age,
        gender=student.gender,
        class_id=student.class_id
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student


# ===========================
# UPDATE STUDENT
# ===========================

def update_student(
    db: Session,
    student_id: int,
    data: StudentUpdate
):

    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if not student:
        raise ValueError("Student not found.")

    classroom = (
        db.query(Classroom)
        .filter(Classroom.id == data.class_id)
        .first()
    )

    if not classroom:
        raise ValueError("Classroom not found.")

    if classroom.status.lower() != "active":
        raise ValueError("Classroom is inactive.")

    if student.class_id != data.class_id:

        total = (
            db.query(Student)
            .filter(Student.class_id == data.class_id)
            .count()
        )

        if total >= classroom.max_students:
            raise ValueError("Classroom is full.")

    code = (
        db.query(Student)
        .filter(
            Student.student_code == data.student_code,
            Student.id != student_id
        )
        .first()
    )

    if code:
        raise ValueError("Student code already exists.")

    email = (
        db.query(Student)
        .filter(
            Student.email == data.email,
            Student.id != student_id
        )
        .first()
    )

    if email:
        raise ValueError("Email already exists.")

    student.student_code = data.student_code
    student.full_name = data.full_name
    student.email = data.email
    student.age = data.age
    student.gender = data.gender
    student.class_id = data.class_id

    db.commit()

    db.refresh(student)

    return student