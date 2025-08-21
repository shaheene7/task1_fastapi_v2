from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db_config import SessionLocal,db_dependency
from schemas.task_schema import TaskCreate, TaskUpdate, TaskResponse
from controllers import task_controller
from models.tasks import Task
from typing import Annotated, Literal

router = APIRouter(prefix="/tasks", tags=["Tasks"])




@router.post("/", response_model=TaskResponse)
async def create_task(task: TaskCreate, db: db_dependency):
     return task_controller.create_task(db, task)


@router.patch("/description/{task_id}", response_model=TaskUpdate)
async def update_description(description: Literal["Not Started", "In Progress", "Done"], db: db_dependency,task_id: int):
    db_task= task_controller.update_description(db, description, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


@router.patch("/title/{task_id}", response_model=TaskUpdate)
async def update_title(title: str, db: db_dependency,task_id: int):
    db_task= task_controller.update_title(db, title, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task

@router.patch("/priority/{task_id}", response_model=TaskUpdate)
async def update_priority(priority: int, db: db_dependency,task_id: int):
    db_task= task_controller.update_priority(db, priority, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


@router.delete("/{task_id}", response_model=dict)
async def delete_task(db: db_dependency, task_id: int):
    return task_controller.delete_task(db, task_id)

@router.get("/", response_model=list[TaskResponse])
async def get_tasks(db: db_dependency):
    return task_controller.get_tasks(db)