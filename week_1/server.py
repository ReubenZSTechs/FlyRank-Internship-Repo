from fastapi import FastAPI

app = FastAPI()

@app.get("/api/hello")
def hello_world():
    return {
        "message": "Hello World"
    }


@app.get("/api/hello/{name}")
def hello_person(name: str):
    return {
        "message": f"Hello, {name}"
    }