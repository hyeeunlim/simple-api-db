from app.services.task import (
    create_new_task,
    update_existing_task,
    delete_existing_task,
    list_tasks,
    get_task_or_fail,
)
from app.schemas.task import TaskResponse, TaskCreate, TaskUpdate
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=list[TaskResponse], status_code=status.HTTP_200_OK)
def get_tasks(completed: bool | None = None, db: Session = Depends(get_db)):
    return list_tasks(db, completed)


@router.get("/{id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def get_task(id: int, db: Session = Depends(get_db)):
    return get_task_or_fail(db, id)


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return create_new_task(db, task)


@router.put("/{id}", response_model=TaskResponse, status_code=status.HTTP_200_OK)
def update_task(id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    return update_existing_task(db, id, task)


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(id: int, db: Session = Depends(get_db)):
    delete_existing_task(db, id)
