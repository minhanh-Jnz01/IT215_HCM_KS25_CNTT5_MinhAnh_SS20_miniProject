from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    student_code: str = Field(..., min_length=2)
    full_name: str = Field(..., min_length=2)
    email: EmailStr
    class_id: int


class StudentUpdate(BaseModel):
    student_code: str = Field(..., min_length=2)
    full_name: str = Field(..., min_length=2)
    email: EmailStr
    class_id: int