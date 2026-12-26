from fastapi import FastAPI
from calc import add

app = FastAPI(title="GURUMOORTHI Calc")

@app.get("/")
def home():
    return {"status": "ok", "app": "GURUMOORTHI"}

@app.get("/add")
def api_add(a: float, b: float):
    return {"result": add(a, b)}
