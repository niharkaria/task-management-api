from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.routes import task
from app.routes import auth

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(lifespan=lifespan)
app.include_router(task.router)
app.include_router(auth.router)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Task Management API!"}

@app.get("/health")
async def health_check():
    return {'status': 'healthy'}