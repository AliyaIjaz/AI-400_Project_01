# FastAPI Integration with SQLModel

## Table of Contents
- Database Setup
- Dependency Injection
- Async Sessions
- CRUD Endpoints
- Request/Response Models
- Error Handling
- Pagination

## Database Setup

### Create Engine and Session

```python
# app/database.py
from sqlmodel import create_engine, Session
from typing import Generator

# SQLite for development
DATABASE_URL = "sqlite:///./database.db"
# PostgreSQL for production
# DATABASE_URL = "postgresql://user:password@localhost/dbname"

# Create engine with connection pooling
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Log SQL queries (disable in production)
    connect_args={"check_same_thread": False}  # Only for SQLite
)

def get_session() -> Generator[Session, None, None]:
    """Dependency to get database session."""
    with Session(engine) as session:
        yield session
```

### Initialize Database on Startup

```python
# app/main.py
from fastapi import FastAPI
from sqlmodel import SQLModel
from app.database import engine

app = FastAPI()

@app.on_event("startup")
def on_startup():
    """Create database tables on startup."""
    SQLModel.metadata.create_all(engine)
```

## Dependency Injection

### Basic Session Dependency

```python
from fastapi import Depends
from sqlmodel import Session
from app.database import get_session

@app.get("/tasks")
def get_tasks(session: Session = Depends(get_session)):
    """Endpoint with database session injected."""
    tasks = session.exec(select(Task)).all()
    return tasks
```

### Current User Dependency

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
) -> User:
    """Get current user from token."""
    token = credentials.credentials
    # Validate token and get user_id (simplified)
    user_id = decode_token(token)
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication"
        )
    return user
```

## Async Sessions

### Setup Async Engine

```python
# app/database.py
from sqlmodel.ext.asyncio.session import AsyncSession, AsyncEngine
from sqlalchemy.ext.asyncio import create_async_engine
from typing import AsyncGenerator

# Async database URL (note: 'postgresql+asyncpg' for PostgreSQL)
DATABASE_URL = "sqlite+aiosqlite:///./database.db"

async_engine = create_async_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Async session dependency."""
    async with AsyncSession(async_engine) as session:
        yield session
```

### Async Endpoints

```python
from fastapi import Depends
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

@app.get("/tasks")
async def get_tasks(session: AsyncSession = Depends(get_async_session)):
    """Async endpoint with database access."""
    result = await session.execute(select(Task))
    tasks = result.scalars().all()
    return tasks

@app.post("/tasks")
async def create_task(
    task: TaskCreate,
    session: AsyncSession = Depends(get_async_session)
):
    """Async create endpoint."""
    db_task = Task.from_orm(task)
    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)
    return db_task
```

## CRUD Endpoints

### Complete CRUD Example

```python
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List

app = FastAPI()

# CREATE
@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """Create a new task."""
    db_task = Task.model_validate(task, update={"user_id": current_user.id})
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

# READ (list)
@app.get("/tasks", response_model=List[Task])
def list_tasks(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """List all tasks for current user."""
    statement = select(Task).where(
        Task.user_id == current_user.id
    ).offset(skip).limit(limit)
    tasks = session.exec(statement).all()
    return tasks

# READ (single)
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(
    task_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """Get a specific task."""
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return task

# UPDATE
@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """Update a task."""
    db_task = session.get(Task, task_id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    if db_task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    # Update only provided fields
    task_data = task_update.model_dump(exclude_unset=True)
    for key, value in task_data.items():
        setattr(db_task, key, value)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

# DELETE
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """Delete a task."""
    task = session.get(Task, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    session.delete(task)
    session.commit()
    return None
```

## Request/Response Models

### Separate Models for Different Operations

```python
from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

# Database model (table=True)
class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = None
    is_completed: bool = Field(default=False)
    user_id: int = Field(foreign_key="user.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Request model for creation (no id, no timestamps)
class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None

# Request model for updates (all fields optional)
class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None

# Response model (read from database)
class TaskRead(SQLModel):
    id: int
    title: str
    description: Optional[str]
    is_completed: bool
    created_at: datetime

# Use in endpoint
@app.post("/tasks", response_model=TaskRead)
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    db_task = Task.model_validate(task)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task
```

### Nested Response Models

```python
# Response model with relationships
class TaskReadWithOwner(TaskRead):
    owner: "UserRead"

class UserRead(SQLModel):
    id: int
    username: str

@app.get("/tasks/{task_id}", response_model=TaskReadWithOwner)
def get_task_with_owner(task_id: int, session: Session = Depends(get_session)):
    statement = select(Task).where(Task.id == task_id).options(
        selectinload(Task.owner)
    )
    task = session.exec(statement).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
```

## Error Handling

### Custom Exception Handler

```python
from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    """Handle database integrity errors."""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"detail": "Database integrity error. Possible duplicate or invalid foreign key."}
    )
```

### Validation Errors

```python
from pydantic import ValidationError

@app.exception_handler(ValidationError)
async def validation_error_handler(request: Request, exc: ValidationError):
    """Handle validation errors."""
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": exc.errors()}
    )
```

## Pagination

### Pagination Helper

```python
from typing import Generic, TypeVar, List
from pydantic import BaseModel

T = TypeVar("T")

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int

def paginate(
    session: Session,
    statement,
    page: int = 1,
    size: int = 10
) -> PaginatedResponse:
    """Paginate query results."""
    # Get total count
    total = session.exec(
        select(func.count()).select_from(statement.subquery())
    ).one()

    # Get paginated items
    items = session.exec(
        statement.offset((page - 1) * size).limit(size)
    ).all()

    return PaginatedResponse(
        items=items,
        total=total,
        page=page,
        size=size,
        pages=(total + size - 1) // size
    )
```

### Pagination Endpoint

```python
@app.get("/tasks", response_model=PaginatedResponse[TaskRead])
def list_tasks_paginated(
    page: int = 1,
    size: int = 10,
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    """Get paginated tasks."""
    statement = select(Task).where(Task.user_id == current_user.id)
    return paginate(session, statement, page, size)
```

## Best Practices

1. **Use dependency injection**: For sessions and authentication
2. **Separate request/response models**: Don't expose database models directly
3. **Use async when possible**: Better performance under load
4. **Validate permissions**: Check user owns resource before modifying
5. **Handle errors gracefully**: Return appropriate HTTP status codes
6. **Use pagination**: For list endpoints that could return many items
7. **Close sessions properly**: Use context managers or dependencies
8. **Use transactions**: Group related database operations
9. **Eager load relationships**: Avoid N+1 queries with selectinload
10. **Document endpoints**: Use response_model and status codes
