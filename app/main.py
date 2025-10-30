from fastapi import FastAPI
from app.core.cors import setup_cors
from app.routers import todos

app = FastAPI(title="Todo API")

setup_cors(app)

app.include_router(todos.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Todo API"}
