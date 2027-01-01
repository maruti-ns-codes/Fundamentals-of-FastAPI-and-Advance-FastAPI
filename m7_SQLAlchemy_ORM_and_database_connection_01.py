#SQLAlchemy & ORM
#Engine Entry Point: create_engine() establishes the central gateway to your database.

#To SQLAlchemy

from sqlalchemy import create_engine
engine = create_engine("sqlite:///demo.db")

#ORM
#Class-to-Table Mapping: Maps Python classes to database tables and class attributes to columns.
#Object-to-Row Mapping: Each Python instance represents a single row in the underlying table.
#EXAMPLE — PYTHON OBJECT TO ROW
# Python object
student = Student(name="Asha")


#SQL vs ORM

#SQL — DIRECT QUERY
SELECT * FROM students WHERE id = 1;

#ORM — PYTHON OBJECT LOOKUP
student = db.get(Student, 1)

#Drivers, Engine & Connection Pooling
#Install SQLAlchemy 2.0 & Driver
pip install "sqlalchemy>=2.0" "psycopg[binary]" 

#Engine & Production Pool Options
engine = create_engine(
    "postgresql+psycopg://postgres:password@localhost:5432/students_db",
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
)

#End-to-End app/database.py Setup
#Why Centralize database.py?
#Environment-Driven URL: Read DATABASE_URL from .env instead of hardcoding credentials.
#sessionmaker Factory: Configure autocommit=False and autoflush=False once for predictable transactions.
#Shared DeclarativeBase: All models in app/models.py inherit from Base so metadata stays unified.
#Single Engine Singleton: Avoid creating multiple engines per request, which would exhaust PostgreSQL connections.

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:password@localhost:5432/students_db",
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(
    bind=engine, autocommit=False, autoflush=False
)

class Base(DeclarativeBase):
    pass


#DeclarativeBase, ForeignKey & relationship()
#DeclarativeBase: Collects table metadata across every model class in your project.
#ForeignKey('courses.id'): Enforces referential integrity at the PostgreSQL column level.

#APP/MODELS.PY — ONE-TO-MANY RELATIONSHIP
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Course(Base):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    students: Mapped[list["Student"]] = relationship(back_populates="course")

class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
  
    #relationship(): Provides bidirectional Python navigation (student.course and course.students).
    #back_populates: Keeps both sides of the relationship synchronized in memory.
    course_id: Mapped[int | None] = mapped_column(ForeignKey("courses.id"))
    course: Mapped["Course | None"] = relationship(back_populates="students")








