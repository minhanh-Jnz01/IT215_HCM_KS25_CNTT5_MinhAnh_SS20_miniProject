from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import StudentCreate, StudentUpdate
from response import success_response
from services.student_services import (
    get_students_service,
    get_student_service,
    create_student_service,
    update_student_service
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("")
def get_students(
    keyword: str = None,
    class_id: int = None,
    db: Session = Depends(get_db)
):
    data = get_students_service(
        db,
        keyword,
        class_id
    )

    return success_response(
        200,
        "Lấy danh sách sinh viên thành công!",
        data
    )


@router.get("/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    data = get_student_service(
        student_id,
        db
    )

    return success_response(
        200,
        "Lấy chi tiết sinh viên thành công!",
        data
    )


@router.post(
    "",
    status_code=status.HTTP_201_CREATED
)
def create_student(
    payload: StudentCreate,
    db: Session = Depends(get_db)
):
    data = create_student_service(
        payload,
        db
    )

    return success_response(
        201,
        "Thêm mới sinh viên thành công!",
        data
    )


@router.put("/{student_id}")
def update_student(
    student_id: int,
    payload: StudentUpdate,
    db: Session = Depends(get_db)
):
    data = update_student_service(
        student_id,
        payload,
        db
    )

    return success_response(
        200,
        "Cập nhật sinh viên thành công!",
        data
    )