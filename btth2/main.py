from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.student import delete_student_services, update_student_services, create_student_services, get_all_student_by_id_services, get_all_students_services
from app.schemas.student import StudentCreate, StudentUpdate

app = FastAPI()

@app.get('/students')
def get_all_students(req: Request, db: Session = Depends(get_db)):
    return get_all_students_services(
        db=db,
        req=req
    )

@app.get('/students/{student_id}')
def get_all_student_by_id(student_id: int,req: Request, db: Session = Depends(get_db)):
    return get_all_student_by_id_services(
        db=db,
        req=req,
        student_id=student_id
    )

@app.post('/students')
def create_student(new_student: StudentCreate, req: Request, db: Session = Depends(get_db)):
    return create_student_services(
        req=req,
        db=db,
        new_student=new_student
    )

@app.put('/students/{student_id}')
def update_student(student_id: int,update_student: StudentUpdate, req: Request, db: Session = Depends(get_db)):
    return update_student_services(
        req=req,
        db=db,
        update_student=update_student,
        student_id=student_id
    )

@app.delete('/students/{student_id}')
def delete_student(student_id: int, req: Request, db: Session = Depends(get_db)):
    return delete_student_services(
        req=req,
        db=db,
        student_id=student_id
    )