# Testing Patterns with SQLModel

## Table of Contents
- Test Database Setup
- Pytest Fixtures
- Testing CRUD Operations
- Testing with FastAPI
- Testing Relationships
- Test Data Factories
- Async Testing

## Test Database Setup

### In-Memory SQLite for Tests

```python
# tests/conftest.py
import pytest
from sqlmodel import SQLModel, create_engine, Session
from sqlmodel.pool import StaticPool

@pytest.fixture(name="engine")
def engine_fixture():
    """Create in-memory SQLite engine for testing."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,  # Keep same connection across threads
    )
    SQLModel.metadata.create_all(engine)
    return engine

@pytest.fixture(name="session")
def session_fixture(engine):
    """Create a fresh database session for each test."""
    with Session(engine) as session:
        yield session
```

### Test Database with Cleanup

```python
@pytest.fixture(name="session", autouse=True)
def session_fixture(engine):
    """Create session and rollback after test."""
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection)

    yield session

    session.close()
    transaction.rollback()
    connection.close()
```

## Pytest Fixtures

### Basic Model Fixtures

```python
# tests/conftest.py
import pytest
from datetime import datetime

@pytest.fixture
def user_data():
    """Sample user data."""
    return {
        "username": "testuser",
        "email": "test@example.com"
    }

@pytest.fixture
def user(session, user_data):
    """Create a test user."""
    user = User(**user_data)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

@pytest.fixture
def task_data(user):
    """Sample task data."""
    return {
        "title": "Test Task",
        "description": "Test description",
        "user_id": user.id
    }

@pytest.fixture
def task(session, task_data):
    """Create a test task."""
    task = Task(**task_data)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
```

### Fixture with Multiple Records

```python
@pytest.fixture
def tasks(session, user):
    """Create multiple test tasks."""
    tasks = [
        Task(title=f"Task {i}", user_id=user.id)
        for i in range(5)
    ]
    session.add_all(tasks)
    session.commit()
    for task in tasks:
        session.refresh(task)
    return tasks
```

## Testing CRUD Operations

### Test Create

```python
# tests/test_crud.py
from sqlmodel import select

def test_create_task(session, user):
    """Test creating a task."""
    task = Task(
        title="New Task",
        description="Task description",
        user_id=user.id
    )
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.id is not None
    assert task.title == "New Task"
    assert task.user_id == user.id
    assert task.is_completed is False

def test_create_task_with_validation(session, user):
    """Test task creation with validation."""
    # Should raise validation error for empty title
    with pytest.raises(ValidationError):
        Task(title="", user_id=user.id)
```

### Test Read

```python
def test_read_task(session, task):
    """Test reading a task by ID."""
    db_task = session.get(Task, task.id)

    assert db_task is not None
    assert db_task.id == task.id
    assert db_task.title == task.title

def test_read_nonexistent_task(session):
    """Test reading a task that doesn't exist."""
    task = session.get(Task, 999)
    assert task is None

def test_list_tasks(session, tasks):
    """Test listing all tasks."""
    statement = select(Task)
    result = session.exec(statement).all()

    assert len(result) == 5
```

### Test Update

```python
def test_update_task(session, task):
    """Test updating a task."""
    task.title = "Updated Title"
    task.is_completed = True
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.title == "Updated Title"
    assert task.is_completed is True

def test_update_partial(session, task):
    """Test partial update."""
    original_description = task.description

    task.title = "New Title"
    session.add(task)
    session.commit()
    session.refresh(task)

    assert task.title == "New Title"
    assert task.description == original_description
```

### Test Delete

```python
def test_delete_task(session, task):
    """Test deleting a task."""
    task_id = task.id
    session.delete(task)
    session.commit()

    deleted_task = session.get(Task, task_id)
    assert deleted_task is None

def test_soft_delete(session, task):
    """Test soft delete."""
    task.is_deleted = True
    task.deleted_at = datetime.utcnow()
    session.add(task)
    session.commit()

    # Task still exists but marked deleted
    db_task = session.get(Task, task.id)
    assert db_task is not None
    assert db_task.is_deleted is True
```

## Testing with FastAPI

### FastAPI Test Client Fixture

```python
# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import get_session

@pytest.fixture(name="client")
def client_fixture(session):
    """Create test client with overridden database session."""
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()
```

### Test API Endpoints

```python
# tests/test_api.py

def test_create_task_endpoint(client, user):
    """Test POST /tasks endpoint."""
    response = client.post(
        "/tasks",
        json={"title": "API Task", "description": "Created via API"},
        headers={"Authorization": f"Bearer {user.token}"}
    )

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "API Task"
    assert "id" in data

def test_list_tasks_endpoint(client, tasks, user):
    """Test GET /tasks endpoint."""
    response = client.get(
        "/tasks",
        headers={"Authorization": f"Bearer {user.token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 5

def test_get_task_endpoint(client, task, user):
    """Test GET /tasks/{id} endpoint."""
    response = client.get(
        f"/tasks/{task.id}",
        headers={"Authorization": f"Bearer {user.token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == task.id
    assert data["title"] == task.title

def test_update_task_endpoint(client, task, user):
    """Test PATCH /tasks/{id} endpoint."""
    response = client.patch(
        f"/tasks/{task.id}",
        json={"is_completed": True},
        headers={"Authorization": f"Bearer {user.token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["is_completed"] is True

def test_delete_task_endpoint(client, task, user):
    """Test DELETE /tasks/{id} endpoint."""
    response = client.delete(
        f"/tasks/{task.id}",
        headers={"Authorization": f"Bearer {user.token}"}
    )

    assert response.status_code == 204

def test_unauthorized_access(client, task):
    """Test accessing task without authentication."""
    response = client.get(f"/tasks/{task.id}")
    assert response.status_code == 401
```

## Testing Relationships

### Test One-to-Many Relationship

```python
def test_user_tasks_relationship(session, user):
    """Test user can access their tasks."""
    # Create tasks for user
    tasks = [
        Task(title=f"Task {i}", user_id=user.id)
        for i in range(3)
    ]
    session.add_all(tasks)
    session.commit()

    # Refresh user to load relationship
    session.refresh(user)

    assert len(user.tasks) == 3
    assert all(task.user_id == user.id for task in user.tasks)

def test_task_owner_relationship(session, task, user):
    """Test task can access owner."""
    session.refresh(task)
    assert task.owner.id == user.id
    assert task.owner.username == user.username
```

### Test Many-to-Many Relationship

```python
def test_task_tags_relationship(session, task):
    """Test task with multiple tags."""
    # Create tags
    tags = [
        Tag(name="urgent"),
        Tag(name="work")
    ]
    task.tags = tags
    session.add(task)
    session.commit()
    session.refresh(task)

    assert len(task.tags) == 2
    assert any(tag.name == "urgent" for tag in task.tags)
```

## Test Data Factories

### Factory Pattern with Factory Boy

```python
# tests/factories.py
import factory
from datetime import datetime

class UserFactory(factory.Factory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")

class TaskFactory(factory.Factory):
    class Meta:
        model = Task

    title = factory.Faker("sentence", nb_words=4)
    description = factory.Faker("text")
    is_completed = False
    user_id = factory.SubFactory(UserFactory)

# Usage in tests
def test_with_factory(session):
    """Test using factories."""
    user = UserFactory()
    task = TaskFactory(user_id=user.id)

    session.add_all([user, task])
    session.commit()

    assert task.user_id == user.id
```

### Simple Factory Functions

```python
# tests/factories.py

def create_user(session, **kwargs):
    """Factory function for user."""
    defaults = {
        "username": "testuser",
        "email": "test@example.com"
    }
    defaults.update(kwargs)
    user = User(**defaults)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

def create_task(session, user=None, **kwargs):
    """Factory function for task."""
    if user is None:
        user = create_user(session)

    defaults = {
        "title": "Test Task",
        "user_id": user.id
    }
    defaults.update(kwargs)
    task = Task(**defaults)
    session.add(task)
    session.commit()
    session.refresh(task)
    return task
```

## Async Testing

### Async Test Fixtures

```python
# tests/conftest.py
import pytest
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine

@pytest.fixture
async def async_engine():
    """Create async engine for tests."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        echo=True
    )

    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

    yield engine
    await engine.dispose()

@pytest.fixture
async def async_session(async_engine):
    """Create async session."""
    async with AsyncSession(async_engine) as session:
        yield session
```

### Async Test Examples

```python
import pytest

@pytest.mark.asyncio
async def test_create_task_async(async_session, user):
    """Test async task creation."""
    task = Task(title="Async Task", user_id=user.id)
    async_session.add(task)
    await async_session.commit()
    await async_session.refresh(task)

    assert task.id is not None

@pytest.mark.asyncio
async def test_read_task_async(async_session, task):
    """Test async task read."""
    result = await async_session.execute(
        select(Task).where(Task.id == task.id)
    )
    db_task = result.scalar_one()

    assert db_task.id == task.id
```

## Best Practices

1. **Use in-memory databases**: Fast and isolated tests
2. **Create fresh fixtures**: Each test gets clean data
3. **Test edge cases**: Empty data, invalid input, not found scenarios
4. **Test relationships**: Verify foreign keys and joins work
5. **Test validation**: Ensure model validators work correctly
6. **Mock external services**: Don't depend on external APIs
7. **Use factories**: Generate test data easily
8. **Test transactions**: Verify rollback behavior
9. **Test async code**: If using async, test it
10. **Organize tests**: Group by feature or model
