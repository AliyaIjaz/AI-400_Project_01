# FastAPI Testing

## Setup

### Installation

```bash
uv add --dev pytest pytest-cov httpx
```

### Project Structure

```
project/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── api/
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_api.py
│   └── test_database.py
└── pyproject.toml
```

### Configuration

**pytest.ini:**
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

## Basic Testing

### Test Client

**conftest.py:**
```python
import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)
```

**test_api.py:**
```python
def test_read_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_item(client):
    response = client.post(
        "/items/",
        json={"name": "Test Item", "price": 10.5}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test Item"
    assert data["price"] == 10.5
    assert "id" in data

def test_get_item(client):
    # Create item
    create_response = client.post(
        "/items/",
        json={"name": "Test", "price": 5.0}
    )
    item_id = create_response.json()["id"]

    # Get item
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["id"] == item_id

def test_item_not_found(client):
    response = client.get("/items/9999")
    assert response.status_code == 404
```

## Database Testing

### Test Database Setup

**conftest.py:**
```python
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app

# Use in-memory SQLite for tests
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture
def db_engine():
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session(db_engine):
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=db_engine
    )
    session = TestingSessionLocal()
    yield session
    session.close()

@pytest.fixture
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()
```

**test_database.py:**
```python
from app import models

def test_create_user(client, db_session):
    response = client.post(
        "/users/",
        json={"username": "test", "email": "test@example.com", "password": "secret"}
    )
    assert response.status_code == 200

    # Verify in database
    user = db_session.query(models.User).filter(
        models.User.username == "test"
    ).first()
    assert user is not None
    assert user.email == "test@example.com"

def test_duplicate_user(client):
    user_data = {"username": "test", "email": "test@example.com", "password": "secret"}

    # Create first user
    response1 = client.post("/users/", json=user_data)
    assert response1.status_code == 200

    # Try to create duplicate
    response2 = client.post("/users/", json=user_data)
    assert response2.status_code == 400
```

## Authentication Testing

**conftest.py:**
```python
@pytest.fixture
def test_user(db_session):
    from app.models import User
    from app.core.security import get_password_hash

    user = User(
        username="testuser",
        email="test@example.com",
        hashed_password=get_password_hash("testpass"),
        is_active=True
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

@pytest.fixture
def auth_token(client, test_user):
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass"}
    )
    return response.json()["access_token"]

@pytest.fixture
def auth_client(client, auth_token):
    client.headers = {
        **client.headers,
        "Authorization": f"Bearer {auth_token}"
    }
    return client
```

**test_auth.py:**
```python
def test_login(client, test_user):
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_invalid_credentials(client, test_user):
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "wrongpass"}
    )
    assert response.status_code == 401

def test_protected_endpoint(auth_client):
    response = auth_client.get("/users/me")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

def test_protected_endpoint_no_auth(client):
    response = client.get("/users/me")
    assert response.status_code == 401
```

## Async Testing

```bash
uv add --dev pytest-asyncio
```

**test_async.py:**
```python
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_async_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
    assert response.status_code == 200
```

## Parametrized Tests

```python
import pytest

@pytest.mark.parametrize("item_id,expected_status", [
    (1, 200),
    (2, 200),
    (9999, 404),
])
def test_get_item_parametrized(client, item_id, expected_status):
    # Setup: create items 1 and 2
    if item_id in [1, 2]:
        client.post("/items/", json={"name": f"Item {item_id}", "price": 10.0})

    response = client.get(f"/items/{item_id}")
    assert response.status_code == expected_status
```

## Mocking External Services

```python
from unittest.mock import patch, MagicMock

def test_external_api_call(client):
    with patch('app.services.external_api.get_data') as mock_get:
        mock_get.return_value = {"data": "mocked"}

        response = client.get("/external-data")
        assert response.status_code == 200
        assert response.json() == {"data": "mocked"}
        mock_get.assert_called_once()
```

## Coverage

### Run Tests with Coverage

```bash
# Run tests with coverage
uv run pytest --cov=app tests/

# Generate HTML report
uv run pytest --cov=app --cov-report=html tests/

# View report
open htmlcov/index.html
```

### Coverage Configuration

**.coveragerc:**
```ini
[run]
source = app
omit =
    */tests/*
    */__init__.py
    */venv/*

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
```

## Best Practices

1. **Use test database** - never test against production data
2. **Isolate tests** - each test should be independent
3. **Use fixtures** - share common setup across tests
4. **Test edge cases** - not just happy paths
5. **Mock external services** - don't make real API calls
6. **Test authentication** - verify protected endpoints
7. **Aim for high coverage** - target 80%+ code coverage
8. **Use meaningful names** - `test_create_user_with_invalid_email`
9. **Test error handling** - verify proper error responses
10. **Keep tests fast** - use in-memory databases, avoid sleep()

## Running Tests

```bash
# Run all tests
uv run pytest

# Run specific test file
uv run pytest tests/test_api.py

# Run specific test
uv run pytest tests/test_api.py::test_create_item

# Run with verbose output
uv run pytest -v

# Run with coverage
uv run pytest --cov=app

# Run in parallel (install pytest-xdist)
uv run pytest -n auto
```
