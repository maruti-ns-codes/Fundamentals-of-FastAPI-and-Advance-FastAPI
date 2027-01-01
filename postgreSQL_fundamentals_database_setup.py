#PostgreSQL & Engine Comparison
#PostgreSQL is an open-source relational database that stores structured data in tables.

#-- Create a dedicated project database
CREATE DATABASE students_db;

$-- Connect in psql CLI:
\c students_db

# Example connection URL formats
# PostgreSQL: postgresql://user:password@localhost:5432/db
# MySQL:      mysql+pymysql://user:password@localhost/db
# SQLite:     sqlite:///./app.db

#Install & Use PostgreSQL and pgAdmin
# 1. Check PostgreSQL client is installed
psql --version

# 2. Connect to local PostgreSQL server via CLI
psql -U postgres -h localhost -p 5432

# 3. Useful psql meta-commands:
# \l          -> List all databases
# \c mydb     -> Connect to 'mydb'
# \dt         -> List tables in current database
# \d students -> Inspect columns of 'students'
# \q          -> Quit psql

#Databases, Tables, Rows & Columns
#Create a Database and Tables
CREATE DATABASE students_db;

-- Connect to students_db, then:
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100)
);
SELECT name, age FROM students;

#SQL Data Types in PostgreSQL
#Choose a type that matches the value, such as INTEGER, VARCHAR, BOOLEAN or DATE.
CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    fee NUMERIC(8, 2) DEFAULT 0.00,
    active BOOLEAN DEFAULT TRUE,
    start_date DATE,
    created_at TIMESTAMP DEFAULT NOW()
);

#Primary Keys and Foreign Keys
#Pro Tip: Always index foreign key columns in large tables for faster JOIN performance.
CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    title VARCHAR(100)
);

CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    course_id INTEGER REFERENCES courses(id)
        ON DELETE SET NULL
);

#Constraints: NOT NULL, UNIQUE, CHECK & DEFAULT
#Constraints protect data by requiring values, preventing duplicates, checking rules and setting defaults.
#NOT NULL — Rejects rows where the column value is missing
#UNIQUE — Ensures no two rows share the same value (e.g., email)
#CHECK (...) — Enforces custom boolean rules (e.g., age >= 1)
#DEFAULT — Supplies an automatic fallback when omitted on INSERT
💡 Pro Tip: Enforce rules in both Pydantic (API layer) and PostgreSQL (DB layer) for defense in depth.
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    age INTEGER CHECK (age >= 1),
    active BOOLEAN DEFAULT TRUE
);

#-- Valid insert (active defaults to TRUE):
INSERT INTO students (id, email, age)
VALUES (1, 'asha@example.com', 21);

#CREATE, INSERT, SELECT, UPDATE & DELETE
#These SQL commands create tables, add rows, read rows, change rows and remove rows.
#CREATE TABLE — Defines a new table schema (DDL)
#INSERT INTO — Adds new records into a table
#SELECT — Queries and retrieves matching records
#UPDATE ... WHERE — Modifies existing rows safely
#DELETE FROM ... WHERE — Removes specific rows
💡 Pro Tip: Use 'RETURNING *' at the end of INSERT/UPDATE in PostgreSQL to get the affected row immediately.

#-- Add a new row
INSERT INTO students (id, email, age)
VALUES (1, 'asha@example.com', 21);

#-- Read all rows
SELECT * FROM students;

#-- Update an existing row
UPDATE students SET age = 22 WHERE id = 1;

#-- Remove a row
DELETE FROM students WHERE id = 1;

#Filtering & Sorting: WHERE, ORDER BY & LIMIT
#WHERE filters rows, ORDER BY sorts them and LIMIT restricts the number returned.
#WHERE — Filters rows using operators (=, >=, <, AND, OR, ILIKE)
#ORDER BY — Sorts ascending (ASC, default) or descending (DESC)
#LIMIT — Caps the result count (essential for API pagination)
#OFFSET — Skips N rows when paired with LIMIT for page numbers
💡 Pro Tip: In PostgreSQL, use 'ILIKE' for case-insensitive pattern matching (e.g., WHERE email ILIKE '%@example.com').

SELECT id, email, age
FROM students
WHERE age >= 18 AND active = TRUE
ORDER BY age DESC
LIMIT 5 OFFSET 0;





