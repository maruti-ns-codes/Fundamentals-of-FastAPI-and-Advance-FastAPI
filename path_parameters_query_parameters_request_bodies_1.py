#Path Parameters
#A path parameter is part of the URL and usually identifies one resource.
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {"student_id": student_id}

# Example Request:
# GET /students/12
#
# JSON Response:
# {"student_id": 12}

#Query Parameters
#Filtering, Searching & Pagination
#Query parameters appear after ? and are useful for filtering, searching and pagination. Appended to the URL as key=value pairs after '?'

@app.get("/students")
def search_students(course: str = "Python"):
    return {"course": course}

# Example Request:
# GET /students?course=AI
#
# JSON Response:
# {"course": "AI"}

#Optional Parameters and Defaults
#Providing Fallback Values
#A parameter with a default can be omitted; the default is used when no value is supplied.
@app.get("/greet")
def greet(name: str = "Guest"):
    return {"message": f"Hello {name}"}

# Request 1: GET /greet
# -> {"message": "Hello Guest"}
#
# Request 2: GET /greet?name=Asha
# -> {"message": "Hello Asha"}


#Request Body
#A request body usually contains JSON data sent to create or update a resource.
#Commonly used with POST, PUT, and PATCH methods
from pydantic import BaseModel

class StudentIn(BaseModel):
    name: str
    age: int

@app.post("/students")
def create_student(student: StudentIn):
    return student





