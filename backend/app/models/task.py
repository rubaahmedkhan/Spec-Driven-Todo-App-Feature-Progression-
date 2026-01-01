"""
Task database model
"""
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime, date
from enum import Enum
import uuid


class PriorityEnum(str, Enum):
    """Task priority levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Task(SQLModel, table=True):
    """Task model for todo items"""

    __tablename__ = "tasks"

    id: str = Field(
        default_factory=lambda: str(uuid.uuid4()),
        primary_key=True,
        index=True
    )
    user_id: str = Field(foreign_key="users.id", index=True)
    title: str = Field(max_length=255)
    description: str = Field(default="", max_length=2000)
    completed: bool = Field(default=False, index=True)
    priority: PriorityEnum = Field(default=PriorityEnum.MEDIUM, index=True)
    category: str = Field(default="General", max_length=100)
    due_date: Optional[date] = Field(default=None, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
