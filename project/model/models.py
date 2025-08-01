from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.ext.automap import automap_base
from pydantic import BaseModel
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.ext.automap import automap_base


DATABASE_URI = "postgresql://postgres:2023@localhost:5432/learn"

engine = create_engine(DATABASE_URI)
session = Session(engine)

Base = automap_base()
Base.prepare(engine, reflect=True)


Student = Base.classes.student

class StudentSchema(BaseModel):
    name: str
    address: str

class GetStudentSchema(BaseModel):
    student_id: int