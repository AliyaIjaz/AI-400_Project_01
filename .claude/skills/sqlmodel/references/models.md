# SQLModel Model Patterns

## Table of Contents
- Basic Model Definition
- Field Types and Constraints
- Validation with Pydantic
- Relationships (One-to-Many, Many-to-Many)
- Indexes and Unique Constraints
- Soft Deletes and Timestamps
- Model Inheritance

## Basic Model Definition

```python
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Task(SQLModel, table=True):
    """Basic task model with common fields."""
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    is_completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
```

## Field Types and Constraints

```python
from sqlmodel import Field
from typing import Optional
from datetime import datetime, date
from enum import Enum

class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Task(SQLModel, table=True):
    # String fields with constraints
    title: str = Field(min_length=1, max_length=200)
    email: str = Field(regex=r"^[\w\.-]+@[\w\.-]+\.\w+$")

    # Numeric fields with constraints
    priority_score: int = Field(ge=1, le=10)  # Between 1-10
    estimated_hours: Optional[float] = Field(default=None, ge=0)

    # Enum fields
    priority: Priority = Field(default=Priority.MEDIUM)

    # Date/time fields
    due_date: Optional[date] = None
    completed_at: Optional[datetime] = None

    # JSON field (stored as JSON in database)
    metadata: Optional[dict] = Field(default=None, sa_column=Column(JSON))
```

## Validation with Pydantic

```python
from sqlmodel import Field, SQLModel
from pydantic import validator, root_validator
from datetime import datetime

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    start_date: Optional[datetime] = None
    due_date: Optional[datetime] = None

    @validator('title')
    def title_must_not_be_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Title cannot be empty or whitespace')
        return v.strip()

    @root_validator
    def check_dates(cls, values):
        start = values.get('start_date')
        due = values.get('due_date')
        if start and due and due < start:
            raise ValueError('due_date must be after start_date')
        return values
```

## Relationships

### One-to-Many (User has many Tasks)

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    email: str = Field(unique=True)

    # Relationship to tasks
    tasks: List["Task"] = Relationship(back_populates="owner")

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str

    # Foreign key to user
    user_id: Optional[int] = Field(default=None, foreign_key="user.id")

    # Relationship to user
    owner: Optional[User] = Relationship(back_populates="tasks")
```

### Many-to-Many (Tasks and Tags)

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List

# Link table for many-to-many
class TaskTagLink(SQLModel, table=True):
    task_id: Optional[int] = Field(default=None, foreign_key="task.id", primary_key=True)
    tag_id: Optional[int] = Field(default=None, foreign_key="tag.id", primary_key=True)

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str

    # Many-to-many relationship
    tags: List["Tag"] = Relationship(back_populates="tasks", link_model=TaskTagLink)

class Tag(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(unique=True, index=True)

    # Many-to-many relationship
    tasks: List[Task] = Relationship(back_populates="tags", link_model=TaskTagLink)
```

## Indexes and Unique Constraints

```python
from sqlmodel import Field, SQLModel
from sqlalchemy import UniqueConstraint, Index

class Task(SQLModel, table=True):
    __table_args__ = (
        UniqueConstraint('user_id', 'title', name='unique_user_task'),
        Index('idx_user_status', 'user_id', 'is_completed'),
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    title: str = Field(index=True)  # Single column index
    is_completed: bool = Field(default=False)
```

## Soft Deletes and Timestamps

```python
from sqlmodel import Field, SQLModel
from datetime import datetime
from typing import Optional

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str

    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Soft delete
    deleted_at: Optional[datetime] = None
    is_deleted: bool = Field(default=False, index=True)

    def soft_delete(self):
        """Mark record as deleted without removing from database."""
        self.is_deleted = True
        self.deleted_at = datetime.utcnow()
```

## Model Inheritance

```python
from sqlmodel import Field, SQLModel
from datetime import datetime
from typing import Optional

# Base model with common fields
class TimestampModel(SQLModel):
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# Inherit common fields
class User(TimestampModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str

class Task(TimestampModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    user_id: int = Field(foreign_key="user.id")
```

## Best Practices

1. **Use Optional for nullable fields**: `Optional[str] = None`
2. **Set max_length for strings**: Prevents database issues
3. **Add indexes**: On foreign keys and frequently queried fields
4. **Use enums**: For fields with fixed set of values
5. **Validate data**: Use Pydantic validators for complex rules
6. **Timestamp everything**: Track created_at and updated_at
7. **Consider soft deletes**: For data that should be recoverable
