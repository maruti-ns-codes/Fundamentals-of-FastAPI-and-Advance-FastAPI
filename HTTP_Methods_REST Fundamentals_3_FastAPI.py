#HTTP codes in FastAPI

status.HTTP_200_OK                       -------	    Successful GET request
status.HTTP_201_CREATED	                 -------      Successful resource creation
status.HTTP_204_NO_CONTENT                -------    	Successful request without response body
status.HTTP_400_BAD_REQUEST               -------  	  Invalid client request
status.HTTP_401_UNAUTHORIZED              -------    	Authentication required or invalid
status.HTTP_403_FORBIDDEN                 -------	    Access not permitted
status.HTTP_404_NOT_FOUND                 -------  	  Resource not found
status.HTTP_409_CONFLICT                  -------  	  Resource conflict
status.HTTP_422_UNPROCESSABLE_CONTENT	    -------     Request validation error
status.HTTP_500_INTERNAL_SERVER_ERROR     -------   	Unexpected server error

#Example
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    return {"name": "Asha"}

