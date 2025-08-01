
from fastapi import APIRouter, Depends
from project.model.models import *


router = APIRouter(prefix='/api/v1/customer/general')


@router.post("/students")
def create_student(student: StudentSchema):
    session = Session(engine)
    new_student = Student(name=student.name, address=student.address)
    session.add(new_student)
    session.commit()
    return {"message": "created"}

@router.get("/students")
def list_students():
    session = Session(engine)
    students = session.query(Student).all()
    return [{"id": s.id, "name": s.name, "address": s.address} for s in students]

@router.post("/get-students")
def list_students(request: GetStudentSchema):
    student_id = request.student_id
    session = Session(engine)
    s = session.query(Student).filter(Student.id == student_id).first()
    data = {"id": s.id, "name": s.name, "address": s.address}
    return data

@router.put("/students/{student_id}")
def update_student(student_id: int, updated: StudentSchema):
    session = Session(engine)
    student = session.query(Student).get(student_id)
    student.name = updated.name
    student.address = updated.address
    session.commit()
    return {"message": "updated"}

@router.delete("/students/{student_id}")
def delete_student(student_id: int):
    session = Session(engine)
    student = session.query(Student).get(student_id)
    session.delete(student)
    session.commit()
    return {"message": "deleted"}

