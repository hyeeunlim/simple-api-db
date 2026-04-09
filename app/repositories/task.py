from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from sqlalchemy.orm import Session
from sqlalchemy import select


def create_task(db: Session, payload: TaskCreate) -> Task:
    task = Task(**payload.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def update_task(db: Session, task: Task, payload: TaskUpdate) -> Task:
    updated_data = payload.model_dump(exclude_unset=True)

    for prop, value in updated_data.items():
        setattr(task, prop, value)
    db.commit()
    db.refresh(task)
    return task


def get_all_tasks(db: Session, completed: bool | None = None) -> list[Task]:
    query = select(Task)
    if completed is not None:
        query = query.where(Task.completed == completed)
    return list(db.scalars(query).all())


def get_task_by_id(db: Session, id: int) -> Task | None:
    return db.get(Task, id)


def delete_task(db: Session, task: Task) -> None:
    db.delete(task)
    db.commit()
