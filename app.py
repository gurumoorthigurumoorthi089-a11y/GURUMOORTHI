from fastapi import FastAPI
from calc import add

app = FastAPI(title="GURUMOORTHI Calc")

likes = 0


@app.get("/")
def home():
    return {"status": "ok", "app": "GURUMOORTHI", "likes": likes}


@app.get("/add")
def api_add(a: float, b: float):
    return {"result": add(a, b)}


@app.post("/like")
def like_app():
    global likes
    likes += 1
    return {"likes": likes}
