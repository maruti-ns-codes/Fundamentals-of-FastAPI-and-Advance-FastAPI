from fastapi import FastAPI

app = FastAPI()

@app.get("/first")
def first():
    print("Welcome to the Python AI world")
