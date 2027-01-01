#SQLAlchemy Engine & Session Setup

#Use a PostgreSQL driver and SQLAlchemy engine to connect the application to the database.
#Driver: Install 'psycopg[binary]' (Psycopg 3) for modern PostgreSQL support
💡 Pro Tip: Store DATABASE_URL in a '.env' file instead of hardcoding passwords in source code.

pip install "psycopg[binary]"

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

#read database connection engine
DATABASE_URL = (
    "postgresql+psycopg://postgres:password"
    "@localhost:5432/students_db"
)

#create database engine 
#Engine: Manages the underlying database connection pool
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

#create database session factory
#SessionLocal: Creates an isolated DB session per API request
SessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine
)

#Base class for all database models
class Base(DeclarativeBase):
    pass

#Dependency (yield db): Opens session before route, closes safely after
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#Start PostgreSQL with Docker Compose
# docker-compose.yml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_DB: students_db
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:

# Start / check / stop
# docker compose up -d
# docker compose ps
# docker compose do

#Start PostgreSQL Without Docker
#Install PostgreSQL using its installer, start the PostgreSQL service, then create a database in pgAdmin or psql.

# Step 1: Verify local service status (Linux/macOS)
# sudo systemctl status postgresql
# brew services list

# Step 2: In pgAdmin Query Tool or psql:
CREATE DATABASE students_db;

# Step 3: SQLAlchemy URL (replace credentials):
DATABASE_URL = (
    "postgresql+psycopg://postgres:YOUR_PASSWORD"
    "@localhost:5432/students_db"
)




