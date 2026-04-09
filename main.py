from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return "Aqui va a estar todo"
