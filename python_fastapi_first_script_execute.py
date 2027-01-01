#Install the main packages
#virtual env create
py -m venv .venv  
#activate the .venv i mean virtual environment created
.venv\\Scripts\\activate
#install FastAPI "unicorn"
pip install fastapi "uvicorn[standard]" 
#create test file with name of Test.py and run on cammand prompt
python Test.py


#Example with save Test.py
# A simple Python function behaves like a service interface
def get_greeting(name):
    return {"message": f"Hello, {name}"}

print(get_greeting("Asha"))

#Remember the difference:
#- python fastapitest.py → Executes the Python file.
#- uvicorn fastapitest:app --reload → Starts your FastAPI web server.

#Swagger UI and ReDoc
#http://127.0.0.1:8000/docs
#http://127.0.0.1:8000/redoc

