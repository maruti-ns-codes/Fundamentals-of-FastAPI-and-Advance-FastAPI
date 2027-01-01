#Multiple Parameters in One Endpoint
#Using Path, Query & Body Together An endpoint can receive path, query and body values together.
#student_id: int → Extracted from the URL path
#notify: bool = False → Extracted from the query string
#student: StudentIn → Parsed from the JSON request body

@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    notify: bool = False,
    student: StudentIn = ...
):
    return {
        "id": student_id,
        "notify": notify,
        "student": student
    }


#Combining Path, Query and Body Parameters --- Need to response


#Automatic Type Validation
#Type Hints Enforce Input Rules
#Type hints let FastAPI validate and convert compatible values before calling the function.

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id}

# Valid:   GET /items/42  -> {"item_id": 42}
# Invalid: GET /items/abc -> 422 Validation Error








