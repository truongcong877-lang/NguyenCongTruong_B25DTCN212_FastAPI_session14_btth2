from sqlalchemy.orm import Session
from sqlalchemy import desc
from fastapi import Request, HTTPException, status

from app.models.student import StudentModel
from app.schemas.student import create_response, StudentCreate, StudentUpdate

def get_all_students_services(db: Session, req: Request):
    students = db.query(StudentModel).all()

    data = [
        {
            "id": student.id,
            "full_name": student.full_name,
            "email": student.email,
            "major": student.major,
            "gpa": student.gpa
        }
        for student in students
    ]

    return create_response (
        req,
        status.HTTP_200_OK,
        "Lấy toàn bộ danh sách sinh viên",
        data
    )

def get_all_student_by_id_services(db: Session, req: Request, student_id: int):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )
    
    data = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "major": student.major,
        "gpa": student.gpa
    }

    return create_response(
        req,
        status.HTTP_200_OK,
        "Lấy chio tiết sinh viên thành công",
        data
    )

def create_student_services(db: Session, req: Request, new_student: StudentCreate):
    student = StudentModel(
        full_name=new_student.full_name,
        email=new_student.email,
        major=new_student.major,
        gpa=new_student.gpa
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    data = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "major": student.major,
        "gpa": student.gpa
    }

    return create_response(
        req,
        status.HTTP_201_CREATED,
        "Thêm sinh viên thành công",
        data
    )

def update_student_services(db: Session, req: Request, student_id: int, update_student: StudentUpdate):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    update_data = update_student.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    data = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email,
        "major": student.major,
        "gpa": student.gpa
    }

    return create_response(
        req,
        status.HTTP_201_CREATED,
        "Cập nhật sinh viên thành công",
        data
    )

def delete_student_services(db: Session, req: Request, student_id: int):
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )
    
    db.delete(student)
    db.commit()

    return create_response(
        req,
        status.HTTP_200_OK,
        "Xoá sinh viên thành công"
    )