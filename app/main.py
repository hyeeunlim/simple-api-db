from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import date
from typing import Optional


class TaskCreate(BaseModel):
    title: str
    description: str
    completed: bool = False
    due_date: date | None = None


class Task(TaskCreate):
    id: int


app = FastAPI(title="Task App", version="1.0.0")


tasks: dict[int, Task] = {}
last_id = 0


@app.get("/")
def root():
    return {"message": "Task App"}


@app.get("/health")
def check_health():
    return {"status": "ok"}


@app.get("/tasks", response_model=list[Task], status_code=200)
def get_tasks(completed: Optional[bool] = None):
    if completed is None:
        return list(tasks.values())
    return [task for task in list(tasks.values()) if task.completed == completed]


@app.get("/tasks/{id}", response_model=Task, status_code=200)
def get_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[id]


@app.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate):
    global last_id
    last_id += 1
    new_task = Task(id=last_id, **task.model_dump())
    tasks[last_id] = new_task
    return new_task


@app.put("/tasks/{id}", response_model=Task, status_code=200)
def update_task(id: int, task: TaskCreate):
    if id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    tasks[id] = Task(id=id, **task.model_dump())
    return tasks[id]


@app.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")
    del tasks[id]
