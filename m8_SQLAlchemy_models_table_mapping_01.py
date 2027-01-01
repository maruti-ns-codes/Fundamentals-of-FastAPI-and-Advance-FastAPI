#SQLAlchemy Models
#__tablename__: Explicitly sets the table name inside PostgreSQL
class Student(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(primary_key=True)

#Python Classes Mapped to Tables
#Class -> Table: SQLAlchemy maps each model class (e.g., Course) to a database table (courses).
#Attribute -> Column: Typed class attributes define individual table columns.
class Course(Base):
    __tablename__ = "courses"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))


#mapped_column() & SQLAlchemy Data Types
#SQL Type Control: mapped_column() configures the underlying SQL type, length limits, and constraints.
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column

class Student(Base):
    __tablename__ = "students"

    name: Mapped[str] = mapped_column(String(100))
    age: Mapped[int] = mapped_column(Integer)

#Keys, Nullability, Uniqueness & Defaults
class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False
    )
    active: Mapped[bool] = mapped_column(default=True)


#Separate SQLAlchemy Models & Pydantic Schemas
#models.py — SQLAlchemy Models
# models.py
class Student(Base):
    __tablename__ = "students"
    ...

#schemas.py — Pydantic Schemas
# schemas.py
class StudentCreate(BaseModel):
    ...

#Pydantic Create & Update Schemas
#Pydantic Create Schema
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    age: int

#Pydantic Update Schema
class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = None

#Pydantic Response Schema
#Control exactly which fields your FastAPI endpoint exposes to clients.
class StudentRead(BaseModel):
    id: int
    name: str
    email: EmailStr

#Converting Input with model_dump()
payload = StudentCreate(
    name="Asha",
    email="asha@example.com",
    age=21
)

#Easy ORM Construction: Makes unpacking validated input into a SQLAlchemy model effortless: Student(**payload.model_dump()).
data = payload.model_dump()
# {'name': 'Asha', 'email': 'asha@example.com', 'age': 21}


#ConfigDict(from_attributes=True) & model_validate()
#ConfigDict(from_attributes=True)
from pydantic import ConfigDict

class StudentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str

#Model-to-Schema Conversion
#model_validate(): Validates an ORM object's attributes against StudentRead.

student_out = StudentRead.model_validate(student)
return student_out







