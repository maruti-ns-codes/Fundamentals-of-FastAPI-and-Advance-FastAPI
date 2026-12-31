#Step 1: Install Uvicorn
#In your VS Code terminal (your .venv is already activated), execute:
pip install uvicorn
#run the unicorn server
uvicorn fastapitest:app --reload
#save this file as fastapitest.py
#Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)

from fastapi import FastAPI
 
app = FastAPI()
 
@app.get("/")
def home():
    return {"message": "My first API"}
