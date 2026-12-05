from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)
    priority: Literal["Low", "Medium", "High"] = "Medium"

class TaskResponse(BaseModel):

    # Allow conversion from SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: str
    description: str
    priority: Literal["Low", "Medium", "High"]
    status: Literal["Pending", "In Progress", "Completed"]

# Schema for updating an existing task
class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    priority: Literal["Low", "Medium", "High"] | None = None
    status: Literal["Pending", "In Progress", "Completed"] | None = None