# pytest FastAPI Testing Patterns

This reference provides common patterns for testing FastAPI applications with pytest.

## TestClient Setup

FastAPI provides `TestClient` from `starlette.testclient` for testing:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
```

## Common Testing Patterns

### 1. Testing GET Endpoints

**Basic GET request:**
```python
def test_get_items():
    response = client.get("/items/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
```

**GET with path parameters:**
```python
def test_get_item_by_id():
    response = client.get("/items/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
```

**GET with query parameters:**
```python
def test_get_items_with_pagination():
    response = client.get("/items/?skip=0&limit=10")
    assert response.status_code == 200
    items = response.json()
    assert len(items) <= 10
```

### 2. Testing POST Endpoints

**Basic POST with JSON:**
```python
def test_create_item():
    item_data = {
        "name": "Test Item",
        "description": "Test Description",
        "price": 9.99,
        "in_stock": True
    }
    response = client.post("/items/", json=item_data)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == item_data["name"]
    assert data["price"] == item_data["price"]
    assert "id" in data
```

**Testing validation errors:**
```python
def test_create_item_invalid_data():
    invalid_data = {"name": "Test"}  # Missing required fields
    response = client.post("/items/", json=invalid_data)
    assert response.status_code == 422  # Validation error
```

### 3. Testing PUT/PATCH Endpoints

```python
def test_update_item():
    # First create an item
    create_response = client.post("/items/", json={
        "name": "Original",
        "price": 10.0
    })
    item_id = create_response.json()["id"]

    # Update it
    update_data = {"name": "Updated", "price": 15.0}
    response = client.put(f"/items/{item_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated"
    assert data["price"] == 15.0
```

### 4. Testing DELETE Endpoints

```python
def test_delete_item():
    # First create an item
    create_response = client.post("/items/", json={
        "name": "To Delete",
        "price": 5.0
    })
    item_id = create_response.json()["id"]

    # Delete it
    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 200

    # Verify it's deleted
    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404
```

### 5. Testing Error Cases

**404 Not Found:**
```python
def test_get_nonexistent_item():
    response = client.get("/items/99999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()
```

**422 Validation Error:**
```python
def test_create_item_missing_fields():
    response = client.post("/items/", json={})
    assert response.status_code == 422
```

### 6. Testing Response Models

```python
def test_item_response_structure():
    response = client.post("/items/", json={
        "name": "Test",
        "price": 10.0
    })
    data = response.json()

    # Verify all expected fields exist
    assert "id" in data
    assert "name" in data
    assert "price" in data
    assert "created_at" in data
    assert "updated_at" in data
```

## Fixtures for Testing

### conftest.py Patterns

**TestClient fixture:**
```python
import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)
```

**Database fixture (if using database):**
```python
@pytest.fixture
def db_session():
    # Setup test database
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    # Teardown
    Base.metadata.drop_all(bind=engine)
```

**Test data fixture:**
```python
@pytest.fixture
def sample_item():
    return {
        "name": "Sample Item",
        "description": "Sample Description",
        "price": 19.99,
        "in_stock": True
    }
```

## Testing with Dependencies

Override FastAPI dependencies in tests:

```python
from fastapi import Depends

def override_dependency():
    return "test_value"

app.dependency_overrides[get_dependency] = override_dependency

def test_with_overridden_dependency():
    response = client.get("/endpoint")
    assert response.status_code == 200
```

## Parametrized Tests

Test multiple scenarios with `pytest.mark.parametrize`:

```python
@pytest.mark.parametrize("item_id,expected_status", [
    (1, 200),
    (99999, 404),
])
def test_get_item_various_ids(item_id, expected_status):
    response = client.get(f"/items/{item_id}")
    assert response.status_code == expected_status
```

## Test Organization

**Recommended structure:**
```
tests/
├── conftest.py          # Shared fixtures
├── test_items.py        # Tests for items endpoints
├── test_health.py       # Tests for health/utility endpoints
└── test_integration.py  # Integration/E2E tests
```

## Best Practices

1. **Use fixtures** for reusable test data and setup
2. **Test both success and error cases**
3. **Verify response structure** not just status codes
4. **Use descriptive test names** that explain what's being tested
5. **Keep tests independent** - each test should work in isolation
6. **Clean up after tests** if using databases or external resources
7. **Use parametrize** to avoid repetitive test code
8. **Test edge cases** like empty lists, missing fields, invalid IDs
