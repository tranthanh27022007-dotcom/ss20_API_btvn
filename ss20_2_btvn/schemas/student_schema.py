from typing import Optional

from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import Field

from schemas.classroom_schema import ClassroomResponse


class StudentBase(BaseModel):
    student_code: str = Field(
        ...,
        min_length=3,
        max_length=20
    )

    full_name: str = Field(
        ...,
        min_length=2,
        max_length=100
    )

    email: EmailStr

    age: int = Field(
        ...,
        ge=16,
        le=60
    )

    gender: str = Field(
        ...,
        pattern="^(male|female|other)$"
    )

    class_id: int = Field(
        ...,
        ge=1
    )


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentResponse(BaseModel):
    id: int
    student_code: str
    full_name: str
    email: EmailStr
    age: int
    gender: str

    classroom: Optional[ClassroomResponse]

    class Config:
        from_attributes = True