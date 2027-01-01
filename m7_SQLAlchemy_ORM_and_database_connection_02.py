#session unit of work object states

#1. Transient: Created in Python memory; not yet attached to a session or database row.
Student(name='Asha')

#2. Pending: Registered in the session; scheduled to be INSERTed on next flush/commit.
db.add(student) 

#3. Persistent: Synced with a database row and tracked inside the session's Identity Map.
db.commit() / db.get()

#4. Detached: Session is closed; object still exists in Python but can no longer lazy-load.
db.close()

#flush() vs commit() vs refresh()
#session.add(): Places a new ORM object into the session's pending queue.
student = Student(name="Asha", age=21)
db.add(student)       # Stage new object

#session.commit(): Permanently saves the transaction to PostgreSQL.
db.commit()           # Persist the new student

#session.refresh(): Reloads DB-generated defaults/timestamps from PostgreSQL.
db.refresh(student)   # Reload database-generated fields
print(student.id)     # Now populated!

#When to Use db.flush() in End-to-End Flows
#session.flush(): Sends SQL INSERT/UPDATE to DB within the open transaction (gets ID before commit).
#Multi-Table Inserts: Flush a parent Course first to obtain course.id, then assign it to child Student rows in the same atomic transaction.
course = Course(title="FastAPI Pro")
db.add(course)
db.flush()  # generates course.id without committing yet
db.add(Student(name="Asha", course_id=course.id))
db.commit()

#select() Queries & Solving the N+1 Problem
from sqlalchemy import select
from sqlalchemy.orm import selectinload

# 1. Filtered lookup
stmt = select(Student).where(Student.age >= 18).order_by(Student.name)
adults = db.scalars(stmt).all()

# 2. Eager load related course (avoids N+1 queries)
stmt_with_course = (
    select(Student)
    .options(selectinload(Student.course))
)
students = db.scalars(stmt_with_course).all()

#Rolling Back & Closing Sessions
#session.rollback()
try:
    db.commit()
except Exception:
    db.rollback()
    raise

#session.close()
#Release Resources: Closes the session and returns its connection to the engine pool.
db.close()

#Dependency Injection with Depends()
#Reusable Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#Injecting with Depends() & Annotated
from typing import Annotated
from fastapi import Depends

SessionDep = Annotated[Session, Depends(get_db)]

@app.get("/demo")
def demo(db: SessionDep):
    return {"database_session": "provided"}


#Async Engine & AsyncSession in FastAPI
from sqlalchemy.ext.asyncio import (
    create_async_engine, async_sessionmaker, AsyncSession
)

async_engine = create_async_engine(
    #Async Driver: Use postgresql+asyncpg:// (or psycopg async) with create_async_engine().
    "postgresql+asyncpg://postgres:password@localhost:5432/students_db"
)

#async_sessionmaker: Creates AsyncSession instances with expire_on_commit=False.
AsyncSessionLocal = async_sessionmaker(
    async_engine, expire_on_commit=False
)

#Await DB Calls: Use async with AsyncSessionLocal() as db: and await db.execute(...).
#When to Choose: Ideal for high-concurrency async APIs; standard sync Session works great for most CRUD apps.
async def get_async_db() -> AsyncSession:
    async with AsyncSessionLocal() as db:
        yield db

#Overriding get_db() in Pytest
#app.dependency_overrides: Redirects Depends(get_db) to a dedicated test engine/session.

from fastapi.testclient import TestClient
from app.main import app
from app.database import get_db

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)










