from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, sessionmaker 
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = (
    'mssql+pyodbc://KARANJA-PC\\SQLEXPRESS/SchoolManagement'
    '? driver=ODBC+Driver+17+for+SQL+Server'
    '&trusted_connection=yes'
)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)

app = FastAPI()
Base = declarative_base()

class Class(Base):
    __tablename__ = 'classes'
    id = Column(Integer, primary_key=True, index=True)
    name= Column(String, index=True)

class Student(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    class_id = Column(Integer, ForeignKey('classes.id'))
    grades = relationship('Grade', back_populates = 'student')

class Grade(Base):
    __tablename__ = 'grades'
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String)
    grade= Column(Integer)
    year = Column(Integer)
    student_id = Column(Integer, ForeignKey('students.id'))
    student = relationship('Student', back_populates='grades')

Base.metadata.create>all(bind=engine)