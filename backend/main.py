from fastapi import FastAPI
from backend.core.config import settings


app = FastAPI(title=settings.PROJECT_NAME, version=settings.PROJECT_VERSION)
@app.get("/")
def hello():
    return {"message": "Hello, World!"}