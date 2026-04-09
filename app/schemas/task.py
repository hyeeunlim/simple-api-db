from pydantic import BaseModel
from datetime import date


class TaskBase(BaseModel):
    title: str
    description: str
    completed: bool = False
    due_date: date | None = None


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
    due_date: date | None = None


class TaskResponse(TaskBase):
    id: int

    model_config = {"from_attributes": True}
