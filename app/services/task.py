from app.repositories.task import (
    create_task,
    update_task,
    delete_task,
    get_all_tasks,
    get_task_by_id,
)
from app.schemas.task import TaskCreate, TaskUpdate
from app.models.task import Task
from sqlalchemy.orm import Session
from fastapi import HTTPException


def create_new_task(db: Session, payload: TaskCreate) -> Task:
    return create_task(db, payload)


def update_existing_task(db: Session, id: int, payload: TaskUpdate) -> Task:
    task = get_task_or_fail(db, id)
    return update_task(db, task, payload)


def delete_existing_task(db: Session, id: int) -> None:
    task = get_task_or_fail(db, id)
    delete_task(db, task)


def list_tasks(db: Session, completed: bool | None = None) -> list[Task]:
    return get_all_tasks(db, completed)


def get_task_or_fail(db: Session, id: int) -> Task:
    task: Task = get_task_by_id(db, id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
