"""Database models for task management application."""

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime
from enum import Enum


class Priority(str, Enum):
    """Task priority levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Status(str, Enum):
    """Task status options."""
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


# ============================================================================
# User Model
# ============================================================================

class UserBase(SQLModel):
    """Shared user fields."""
    username: str = Field(unique=True, index=True, min_length=3, max_length=50)
    email: str = Field(unique=True, index=True)


class User(UserBase, table=True):
    """User database model."""
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    tasks: List["Task"] = Relationship(back_populates="owner")


class UserCreate(UserBase):
    """User creation model."""
    pass


class UserRead(UserBase):
    """User response model."""
    id: int
    created_at: datetime


# ============================================================================
# Task Model
# ============================================================================

class TaskBase(SQLModel):
    """Shared task fields."""
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    priority: Priority = Field(default=Priority.MEDIUM)
    status: Status = Field(default=Status.TODO)
    due_date: Optional[datetime] = None


class Task(TaskBase, table=True):
    """Task database model."""
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    is_completed: bool = Field(default=False, index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    owner: Optional[User] = Relationship(back_populates="tasks")


class TaskCreate(TaskBase):
    """Task creation model."""
    pass


class TaskUpdate(SQLModel):
    """Task update model - all fields optional."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    priority: Optional[Priority] = None
    status: Optional[Status] = None
    due_date: Optional[datetime] = None
    is_completed: Optional[bool] = None


class TaskRead(TaskBase):
    """Task response model."""
    id: int
    user_id: int
    is_completed: bool
    created_at: datetime
    updated_at: datetime


class TaskReadWithOwner(TaskRead):
    """Task response model with owner details."""
    owner: UserRead
