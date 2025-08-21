from typing import Literal, Optional
from pydantic import BaseModel,conint

class TaskBase(BaseModel):
    title: str
    description: Literal["Not Started", "In Progress", "Done"] 
    priority:conint(ge=0, le=5)  # type: ignore

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    title: Optional[str] = None
    description: Optional[Literal["Not Started", "In Progress", "Done"] ] = None
    priority: Optional[conint(ge=0, le=5)] = None

class TaskResponse(TaskBase):
    id: int
