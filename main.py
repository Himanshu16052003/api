from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    # Use curly braces {} for dictionaries
    return {"message": "API chal rahi hai"}

@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}

@app.get("/sub")
def sub(a: float, b: float):
    return {"result": a - b}

@app.get("/mul")
def mul(a: float, b: float):
    return {"result": a * b}

@app.get("/div")
def div(a: float, b: float):
    if b == 0:
        return {"error": "cannot divide by zero"}
    return {"result": a / b}