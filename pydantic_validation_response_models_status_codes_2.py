#Nested Models for Complex JSON
#A model can contain another model to validate nested JSON

from pydantic import BaseModel
class Address(BaseModel):
    city: str
    pin_code: str
class Student(BaseModel):
    name: str
    address: Address
payload = {
    "name": "Asha",
    "address": {"city": "Hyderabad", 
"pin_code": "500008"}
}
student = Student(**payload)


#Request Validation
#FastAPI validates request data against the model before running the endpoint
@app.post("/students")
def add_student(student: StudentIn):
    return {"accepted": student.name}

#Validation Errors (HTTP 422)
#Invalid request data normally produces a 422 response with details about the fields

# Model requires age to be an integer
class Person(BaseModel):
    age: int
# Sending {"age": "not-a-number"} causes
# 422 Unprocessable Entity validation failure

#Response Models 
#A response model validates and filters the data returned to the client.
class StudentOut(BaseModel):
    id: int
    name: str
@app.get("/students/1", 
response_model=StudentOut)
def read_student():
    return {"id": 1, "name": "Asha"}

#Filtering Output
#The response_model parameter declares the public response schema for a route
@app.get("/status", response_model=dict[str, 
str])
def status_info():
    return {"status": "running"}


#HTTPException
#Custom Status Codes
#Set status_code on a route when the default status is not suitable.
from fastapi import status
@app.post("/items", 
status_code=status.HTTP_201_CREATED)
def create_item():
    return {"message": "Created"}


#Converting Models with model_dump()
#Converting Models with model_dump()
from pydantic import BaseModel, Field
class StudentIn(BaseModel):
    name: str = Field(min_length=2, 
max_length=50)
    age: int = Field(ge=1, le=120)
student = StudentIn(name="Asha", age=21)
data = student.model_dump()
print(data)
# Output: {'name': 'Asha', 'age': 21}













