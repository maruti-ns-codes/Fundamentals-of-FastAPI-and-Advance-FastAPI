# Combine FastAPI, Pydantic, SQLAlchemy, and PostgreSQL to build a complete, production-ready Student Management API.
# What Does CRUD Mean?
# Create: POST
# Read:   GET
# Update: PUT or PATCH
# Delete: DELETE

#Create a Record (POST)
#Read All Records
@app.post("/students", status_code=201)
def create_student(
  #Validate Input: FastAPI parses the request body into StudentCreate.
    payload: StudentCreate,
    db: Session = Depends(get_db)
):
  #Build ORM Object: Unpack payload.model_dump() into Student(**...).
    student = Student(**payload.model_dump())
    db.add(student)
  #Stage & Commit: Call db.add(student) and db.commit() to save to PostgreSQL.
    db.commit()
  #Refresh ID: Call db.refresh(student) so generated fields (like id) are populated.
    db.refresh(student)
  #. Return 201: Use status_code=201 to signal successful resource creation.
    return student


#Read All & Read by ID (GET)
@app.get("/students")
def list_students(db: Session = Depends(get_db)):
  #Collection Query: Executes select(Student) via db.scalars(...).all().
    return db.scalars(select(Student)).all()

#Read Single Record by ID
@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
  #Primary Key Lookup: db.get(Student, student_id) fetches directly by primary key.
    student = db.get(Student, student_id)
    if student is None:
      #404 Guard: Raises HTTPException(404) if the ID does not exist.
        raise HTTPException(404, "Student not found")
    return student



#Full Update (PUT) vs Partial Update (PATCH)
#Update Using PUT (Full Replacement)
#Full Payload: Iterates over payload.model_dump().items() and updates attributes.
for key, value in payload.model_dump().items():
    setattr(student, key, value)
db.commit()
db.refresh(student)

#Partial Update Using PATCH
#exclude_unset=True: Extracts only the fields explicitly sent by the client.
changes = payload.model_dump(exclude_unset=True)
for key, value in changes.items():
    setattr(student, key, value)
db.commit()

#Deleting a Record (DELETE)
@app.delete("/students/{student_id}", status_code=204)
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
  #Fetch & Verify: Look up the record with db.get() first and return 404 if missing.
    student = db.get(Student, student_id)
    if student is None:
        raise HTTPException(404, "Student not found")

  #Mark for Deletion: db.delete(student) schedules the ORM object for removal.
    db.delete(student)
  #Commit Transaction: db.commit() executes the SQL DELETE in PostgreSQL.
    db.commit()
  #Return 204 No Content: Return None with status_code=204 since the resource no longer exists.
    return None  # use status code 204


#Not-Found Records & Transaction Safety
#Handle Not-Found Records (404)
student = db.get(Student, student_id)
if student is None:
    raise HTTPException(status_code=404, detail="Student not found")

#Commit and Rollback (409)
try:
    db.commit()
except IntegrityError:
    db.rollback()
    raise HTTPException(409, "Duplicate email")

# cURL example
curl -X GET http://127.0.0.1:8000/students

# Swagger UI
http://127.0.0.1:8000/docs



