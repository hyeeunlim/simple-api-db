from fastapi import FastAPI
from app.database import engine, Base
from app.routers import task

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task App", version="1.0.0")

app.include_router(task.router)


@app.get("/")
def root():
    return {"message": "Task App"}


@app.get("/health")
def check_health():
    return {"status": "ok"}
