---
name: pytest-writer
description: Write comprehensive pytest tests for FastAPI applications. Use when the user requests testing for FastAPI endpoints, API routes, CRUD operations, or when they ask to "write tests", "add tests", "test the API", "test endpoints", or similar testing-related requests for FastAPI projects. Handles test file creation, fixtures, and common testing patterns.
---

# pytest Writer for FastAPI

Write comprehensive pytest tests for FastAPI applications using best practices and common patterns.

## Quick Start

When the user requests tests for their FastAPI application:

1. **Understand the endpoints** - Read the FastAPI app to identify routes, methods, and models
2. **Choose appropriate patterns** - Refer to [pytest-fastapi-patterns.md](references/pytest-fastapi-patterns.md) for testing patterns
3. **Use templates** - Use [test_template.py](assets/test_template.py) and [conftest.py](assets/conftest.py) as starting points
4. **Write tests** - Create test files that cover the endpoints and functionality

## Testing Workflow

### 1. Analyze the FastAPI Application

Before writing tests, understand:
- Available endpoints and their HTTP methods
- Request/response models (Pydantic models)
- Path parameters, query parameters, and request bodies
- Expected status codes (200, 201, 404, 422, etc.)
- Error cases and validation rules

### 2. Create Test Structure

Organize tests logically:

```
tests/
├── conftest.py              # Shared fixtures
├── test_<resource>.py       # Tests for each resource
└── test_integration.py      # Integration tests (optional)
```

### 3. Write Test Cases

Cover these scenarios for each endpoint:

**For GET endpoints:**
- Successful retrieval (200)
- Not found cases (404)
- Query parameters and pagination
- Response structure validation

**For POST endpoints:**
- Successful creation (201)
- Validation errors (422)
- Required fields validation
- Response includes created data

**For PUT/PATCH endpoints:**
- Successful update (200)
- Not found cases (404)
- Partial updates
- Validation errors (422)

**For DELETE endpoints:**
- Successful deletion (200/204)
- Not found cases (404)
- Verify deletion with subsequent GET

### 4. Use Fixtures Effectively

Create fixtures for:
- TestClient setup
- Sample test data
- Pre-created resources (items, users, etc.)
- Database setup/teardown (if applicable)

See [conftest.py](assets/conftest.py) for fixture examples.

## Common Testing Patterns

### Basic Endpoint Test

```python
def test_endpoint(client):
    response = client.get("/endpoint")
    assert response.status_code == 200
    data = response.json()
    assert "expected_field" in data
```

### Testing with Created Resources

```python
def test_update_item(client):
    # Create
    create_response = client.post("/items/", json={"name": "Test"})
    item_id = create_response.json()["id"]

    # Update
    update_response = client.put(f"/items/{item_id}", json={"name": "Updated"})
    assert update_response.status_code == 200
    assert update_response.json()["name"] == "Updated"
```

### Testing Error Cases

```python
def test_not_found(client):
    response = client.get("/items/99999")
    assert response.status_code == 404

def test_validation_error(client):
    response = client.post("/items/", json={})
    assert response.status_code == 422
```

## Resources

### References

**[pytest-fastapi-patterns.md](references/pytest-fastapi-patterns.md)** - Comprehensive patterns for testing FastAPI:
- TestClient setup
- Testing different HTTP methods (GET, POST, PUT, DELETE)
- Error case testing
- Fixtures and parametrized tests
- Dependency overrides
- Best practices

Read this file when you need detailed examples or encounter specific testing scenarios.

### Templates

**[test_template.py](assets/test_template.py)** - Complete test file template with:
- TestClient initialization
- Test classes for different endpoints
- Success and error case tests
- Example fixtures

Use this as a starting point for new test files. Copy and customize for the specific API being tested.

**[conftest.py](assets/conftest.py)** - Shared fixtures template with:
- TestClient fixture
- Sample data fixtures
- Database reset fixture
- Examples of common fixtures

Place this in the `tests/` directory to make fixtures available to all test files.

## Project Setup for Testing

Ensure the FastAPI project has pytest installed:

```bash
uv add --dev pytest httpx
# or
pip install pytest httpx
```

Note: `httpx` is required by TestClient.

## Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_items.py

# Run with verbose output
pytest -v

# Run and show print statements
pytest -s

# Run tests matching a pattern
pytest -k "test_create"
```

## Best Practices

1. **Test independence** - Each test should work in isolation
2. **Descriptive names** - Use clear test function names that describe what's being tested
3. **AAA pattern** - Arrange, Act, Assert
4. **Cover edge cases** - Empty lists, missing fields, invalid IDs, etc.
5. **Use fixtures** - Avoid repeating setup code
6. **Test error paths** - Don't just test happy paths
7. **Keep tests simple** - One concept per test
8. **Fast tests** - Mock external dependencies when possible
