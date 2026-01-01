"""
Task schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime, date
from app.models.task import PriorityEnum


class CreateTaskInput(BaseModel):
    """Create task request schema"""
    title: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    priority: Optional[PriorityEnum] = Field(PriorityEnum.MEDIUM)
    category: Optional[str] = Field("General", max_length=100)
    due_date: Optional[date] = Field(None)


class UpdateTaskInput(BaseModel):
    """Update task request schema"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    priority: Optional[PriorityEnum] = Field(None)
    category: Optional[str] = Field(None, max_length=100)
    due_date: Optional[date] = Field(None)


class TaskResponse(BaseModel):
    """Task response schema"""
    id: str
    user_id: str
    title: str
    description: str
    completed: bool
    priority: PriorityEnum
    category: str
    due_date: Optional[date]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
