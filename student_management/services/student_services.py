from sqlalchemy.orm import Session
from sqlalchemy import or_

from models import Student, Classroom
from schemas import StudentCreate, StudentUpdate
from exceptions import (
    DataNotFound,
    DataExist,
    ClassFull,
    ClassInactive
)


def get_students_service(
    db: Session,
    keyword: str = None,
    class_id: int = None
):
    query = db.query(Student)

    if keyword:
        query = query.filter(
            or_(
                Student.student_code.ilike(f"%{keyword}%"),
                Student.full_name.ilike(f"%{keyword}%")
            )
        )

    if class_id:
        query = query.filter(
            Student.class_id == class_id
        )

    students = query.all()

    result = []

    for student in students:
        result.append({
            "id": student.id,
            "studentCode": student.student_code,
            "fullName": student.full_name,
            "email": student.email,
            "class": {
                "id": student.classroom.id,
                "classCode": student.classroom.class_code,
                "className": student.classroom.class_name
            }
        })

    return {
        "total": len(result),
        "items": result
    }


def get_student_service(
    student_id: int,
    db: Session
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise DataNotFound("Không tìm thấy sinh viên")

    return {
        "id": student.id,
        "studentCode": student.student_code,
        "fullName": student.full_name,
        "email": student.email,
        "class": {
            "id": student.classroom.id,
            "classCode": student.classroom.class_code,
            "className": student.classroom.class_name
        }
    }


def create_student_service(
    payload: StudentCreate,
    db: Session
):
    classroom = db.query(Classroom).filter(
        Classroom.id == payload.class_id
    ).first()

    if not classroom:
        raise DataNotFound("Không tìm thấy lớp học")

    if classroom.status != "ACTIVE":
        raise ClassInactive("Lớp không hoạt động")

    total_student = db.query(Student).filter(
        Student.class_id == classroom.id
    ).count()

    if total_student >= classroom.max_students:
        raise ClassFull("Lớp đã đầy")

    student_code_exist = db.query(Student).filter(
        Student.student_code == payload.student_code
    ).first()

    if student_code_exist:
        raise DataExist("Mã sinh viên đã tồn tại")

    email_exist = db.query(Student).filter(
        Student.email == payload.email
    ).first()

    if email_exist:
        raise DataExist("Email đã tồn tại")

    new_student = Student(
        student_code=payload.student_code,
        full_name=payload.full_name,
        email=payload.email,
        class_id=payload.class_id
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "id": new_student.id,
        "studentCode": new_student.student_code,
        "fullName": new_student.full_name,
        "email": new_student.email,
        "class": {
            "id": classroom.id,
            "classCode": classroom.class_code,
            "className": classroom.class_name
        }
    }


def update_student_service(
    student_id: int,
    payload: StudentUpdate,
    db: Session
):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise DataNotFound("Không tìm thấy sinh viên")

    student_code_exist = db.query(Student).filter(
        Student.student_code == payload.student_code,
        Student.id != student_id
    ).first()

    if student_code_exist:
        raise DataExist("Mã sinh viên đã tồn tại")

    email_exist = db.query(Student).filter(
        Student.email == payload.email,
        Student.id != student_id
    ).first()

    if email_exist:
        raise DataExist("Email đã tồn tại")

    classroom = db.query(Classroom).filter(
        Classroom.id == payload.class_id
    ).first()

    if not classroom:
        raise DataNotFound("Không tìm thấy lớp học")

    if classroom.status != "ACTIVE":
        raise ClassInactive("Lớp không hoạt động")

    if student.class_id != payload.class_id:
        total_student = db.query(Student).filter(
            Student.class_id == classroom.id
        ).count()

        if total_student >= classroom.max_students:
            raise ClassFull("Lớp đã đầy")

    student.student_code = payload.student_code
    student.full_name = payload.full_name
    student.email = payload.email
    student.class_id = payload.class_id

    db.commit()
    db.refresh(student)

    return {
        "id": student.id,
        "studentCode": student.student_code,
        "fullName": student.full_name,
        "email": student.email,
        "class": {
            "id": classroom.id,
            "classCode": classroom.class_code,
            "className": classroom.class_name
        }
    }