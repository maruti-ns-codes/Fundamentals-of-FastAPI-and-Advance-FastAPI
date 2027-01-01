#HTTP request and response
#Request: method, URL, headers and sometimes a body.
GET /students/3 HTTP/1.1
Host: 127.0.0.1:8000/student/3

#Response: status code, headers and sometimes a response body.
{"id": 3, "name": "Asha"}

#REST treats data as resources, such as students or books.
#Resource URLs identify what data is being addressed.
#Standard HTTP methods describe the requested action.
#Each request is self-contained; it carries the information needed to process it.

GET  /books       # list books
GET  /books/10    # one book
POST /books       # create a book

#HTTP methods
1. GET    ---  Retrieve data          ---  Read

@app.get("/students")
def get_students():
    return [{"id": 1, "name": "Asha"}]


2. POST   ---  Create a resource      ---  Create

@app.post("/students", status_code=201)
def create_student():
    return {"id": 2, "name": "Ravi"}


3. PUT    ---  Replace a resource     ---  Update

@app.put("/students/{student_id}")
def replace_student(student_id: int):
    return {"id": student_id, "name": "New name"}


4. PATCH  ---  Change selected fields ---  Update

@app.patch("/students/{student_id}")
def update_age(student_id: int, age: int):
    return {"id": student_id, "age": age}

5. DELETE ---  Remove a resource      ---  Delete

@app.delete("/students/{student_id}", status_code=204)
def delete_student(student_id: int):
    # Delete from database here
    return None


#Client and server error codes







