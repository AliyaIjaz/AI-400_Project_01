# CRUD Operation Patterns

## Table of Contents
- Session Management
- Create Operations
- Read Operations (Single & Multiple)
- Update Operations
- Delete Operations
- Bulk Operations
- Transaction Management

## Session Management

```python
from sqlmodel import Session, create_engine

# Create engine (do this once at app startup)
sqlite_url = "sqlite:///database.db"
engine = create_engine(sqlite_url, echo=True)

# Use session context manager for operations
with Session(engine) as session:
    # Perform database operations
    pass  # Session automatically commits/rollsback
```

## Create Operations

### Single Record

```python
from sqlmodel import Session

def create_task(session: Session, title: str, description: str) -> Task:
    """Create a new task."""
    task = Task(title=title, description=description)
    session.add(task)
    session.commit()
    session.refresh(task)  # Refresh to get auto-generated id
    return task

# Usage
with Session(engine) as session:
    new_task = create_task(session, "Buy groceries", "Get milk and eggs")
```

### Create with Relationship

```python
def create_task_with_owner(session: Session, title: str, user_id: int) -> Task:
    """Create task and associate with user."""
    task = Task(title=title, user_id=user_id)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
```

### Create with Nested Objects

```python
def create_user_with_tasks(session: Session, username: str, task_titles: list[str]) -> User:
    """Create user and their tasks in one operation."""
    user = User(username=username)
    user.tasks = [Task(title=title) for title in task_titles]
    session.add(user)
    session.commit()
    session.refresh(user)
    return user
```

## Read Operations

### Get by ID

```python
from sqlmodel import select

def get_task(session: Session, task_id: int) -> Optional[Task]:
    """Get task by ID."""
    return session.get(Task, task_id)
```

### Get with Filter

```python
def get_task_by_title(session: Session, title: str) -> Optional[Task]:
    """Get first task matching title."""
    statement = select(Task).where(Task.title == title)
    return session.exec(statement).first()
```

### List All

```python
def get_all_tasks(session: Session) -> list[Task]:
    """Get all tasks."""
    statement = select(Task)
    return session.exec(statement).all()
```

### List with Filters

```python
def get_completed_tasks(session: Session, user_id: int) -> list[Task]:
    """Get completed tasks for a user."""
    statement = select(Task).where(
        Task.user_id == user_id,
        Task.is_completed == True
    )
    return session.exec(statement).all()
```

### Pagination

```python
def get_tasks_paginated(
    session: Session,
    skip: int = 0,
    limit: int = 10
) -> list[Task]:
    """Get tasks with pagination."""
    statement = select(Task).offset(skip).limit(limit)
    return session.exec(statement).all()
```

### Count

```python
from sqlalchemy import func

def count_tasks(session: Session, user_id: int) -> int:
    """Count tasks for a user."""
    statement = select(func.count()).select_from(Task).where(Task.user_id == user_id)
    return session.exec(statement).one()
```

### Ordering

```python
def get_tasks_ordered(session: Session, user_id: int) -> list[Task]:
    """Get tasks ordered by due date."""
    statement = select(Task).where(
        Task.user_id == user_id
    ).order_by(Task.due_date.desc())
    return session.exec(statement).all()
```

### Join and Load Relationships

```python
from sqlmodel import select
from sqlalchemy.orm import selectinload

def get_user_with_tasks(session: Session, user_id: int) -> Optional[User]:
    """Get user with tasks eagerly loaded."""
    statement = select(User).where(User.id == user_id).options(
        selectinload(User.tasks)
    )
    return session.exec(statement).first()
```

## Update Operations

### Update Single Field

```python
def mark_task_complete(session: Session, task_id: int) -> Optional[Task]:
    """Mark task as completed."""
    task = session.get(Task, task_id)
    if task:
        task.is_completed = True
        task.completed_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
    return task
```

### Update Multiple Fields

```python
def update_task(
    session: Session,
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    is_completed: Optional[bool] = None
) -> Optional[Task]:
    """Update task fields."""
    task = session.get(Task, task_id)
    if not task:
        return None

    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if is_completed is not None:
        task.is_completed = is_completed

    task.updated_at = datetime.utcnow()
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
```

### Bulk Update

```python
from sqlalchemy import update

def mark_all_complete(session: Session, user_id: int) -> int:
    """Mark all user's tasks as complete."""
    statement = (
        update(Task)
        .where(Task.user_id == user_id, Task.is_completed == False)
        .values(is_completed=True, completed_at=datetime.utcnow())
    )
    result = session.exec(statement)
    session.commit()
    return result.rowcount
```

## Delete Operations

### Soft Delete

```python
def soft_delete_task(session: Session, task_id: int) -> bool:
    """Soft delete a task."""
    task = session.get(Task, task_id)
    if not task:
        return False

    task.is_deleted = True
    task.deleted_at = datetime.utcnow()
    session.add(task)
    session.commit()
    return True
```

### Hard Delete

```python
def delete_task(session: Session, task_id: int) -> bool:
    """Permanently delete a task."""
    task = session.get(Task, task_id)
    if not task:
        return False

    session.delete(task)
    session.commit()
    return True
```

### Bulk Delete

```python
from sqlalchemy import delete

def delete_completed_tasks(session: Session, user_id: int) -> int:
    """Delete all completed tasks for a user."""
    statement = delete(Task).where(
        Task.user_id == user_id,
        Task.is_completed == True
    )
    result = session.exec(statement)
    session.commit()
    return result.rowcount
```

## Bulk Operations

### Bulk Insert

```python
def create_multiple_tasks(session: Session, tasks_data: list[dict]) -> list[Task]:
    """Create multiple tasks efficiently."""
    tasks = [Task(**data) for data in tasks_data]
    session.add_all(tasks)
    session.commit()
    for task in tasks:
        session.refresh(task)
    return tasks
```

## Transaction Management

### Manual Transaction Control

```python
def transfer_task_ownership(
    session: Session,
    task_id: int,
    old_user_id: int,
    new_user_id: int
) -> bool:
    """Transfer task ownership with explicit transaction."""
    try:
        task = session.get(Task, task_id)
        if not task or task.user_id != old_user_id:
            return False

        task.user_id = new_user_id
        session.add(task)
        session.commit()
        return True
    except Exception:
        session.rollback()
        raise
```

### Savepoints for Partial Rollback

```python
def batch_create_with_validation(
    session: Session,
    tasks_data: list[dict]
) -> tuple[list[Task], list[str]]:
    """Create tasks with individual error handling."""
    created_tasks = []
    errors = []

    for data in tasks_data:
        savepoint = session.begin_nested()
        try:
            task = Task(**data)
            session.add(task)
            session.flush()
            created_tasks.append(task)
        except Exception as e:
            savepoint.rollback()
            errors.append(f"Failed to create task: {e}")
        else:
            savepoint.commit()

    session.commit()
    return created_tasks, errors
```

## Best Practices

1. **Always use context managers**: `with Session(engine) as session:`
2. **Refresh after commit**: To get auto-generated fields like IDs
3. **Use transactions**: Group related operations
4. **Handle exceptions**: Rollback on errors
5. **Eager load relationships**: Avoid N+1 query problems
6. **Use bulk operations**: For inserting/updating many records
7. **Validate before commit**: Check business rules before saving
8. **Update timestamps**: Track when records change
