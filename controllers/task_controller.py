from typing import Annotated, Literal
from fastapi import HTTPException
from pydantic import Field
from sqlalchemy.orm import Session
from models.tasks import Task
from schemas.task_schema import TaskCreate, TaskUpdate
from db_config import db_dependency

def create_task(db: db_dependency, task: TaskCreate):
    db_task = Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def update_description(db: db_dependency, description: Literal["Not Started", "In Progress", "Done"] , task_id: int):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db_task.description = description
    db.commit()
    db.refresh(db_task)
    return db_task


def update_title(db: db_dependency, title: str, task_id: int):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
   
    db_task.title = title 
    db.commit()
    db.refresh(db_task)
    return db_task


def update_priority(db: db_dependency, priority:int, task_id: int):
    if priority >5 or priority <0:
        raise HTTPException(status_code=400,detail="priority should be between 0 to 5")
    
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
  
    db_task.priority = priority     
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db: db_dependency, task_id: int):
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(db_task)
    db.commit()
    return {"message": "Task deleted successfully"}



def get_tasks(db: db_dependency):
    db_tasks = db.query(Task).all()
    return db_tasks