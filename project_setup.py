#Create a virtual environment for an isolated project.
#Activate it and install FastAPI with Uvicorn.
#Record dependencies in requirements.txt.
#Organize application files into a clear folder structure.

#Create a virtual environment
py -m venv .venv

#Activate the virtual environment
#Windows PowerShell
.venv\Scripts\Activate.ps1

#Windows Command Prompt
.venv\Scripts\activate

#Install FastAPI and Uvicorn
pip install fastapi "uvicorn[standard]"

#Understand requirements.txt
#Save installed package versions
pip freeze > requirements.txt

#Install dependencies on another machine
pip install -r requirements.txt

#Project folder structure

|requirements.txt
|_ app/
  |__  __init__.py
  |__  main.py
  |__  model.py
  |__  schemas.py
  |__  database.py

#main.py and the FastAPI object
# main.py
from fastapi import FastAPI

app = FastAPI()

#Run the application
#Start the development server
#uvicorn: starts the ASGI server.(Asynchronous Server Gateway Interface.)
#main:app: imports the app object from main.py
# --reload: restarts the server when code changes are detected.

uvicorn main:app --reload

#Basic debugging
#Use python -m pip to run pip with the currently selected Python interpreter.

python -m pip show fastapi

python -m pip install fastapi
















