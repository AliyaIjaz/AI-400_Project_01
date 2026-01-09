from sqlmodel import Field, SQLModel
from typing import Optional
from pydantic import field_validator


class TaskBase(SQLModel):
    """Base Task model with shared fields."""
    title: str = Field(index=True, max_length=255, min_length=1)
    description: Optional[str] = Field(default=None, max_length=1000)

    @field_validator('title')
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        """Validate that title is not empty or whitespace-only."""
        if not v or not v.strip():
            raise ValueError('Title cannot be empty or whitespace-only')
        return v


class Task(TaskBase, table=True):
    """Task model for database table."""
    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)


class TaskCreate(TaskBase):
    """Schema for creating a new task."""
    pass


class TaskUpdate(SQLModel):
    """Schema for updating a task (all fields optional)."""
    title: Optional[str] = Field(default=None, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)


class TaskResponse(TaskBase):
    """Schema for task response."""
    id: int
