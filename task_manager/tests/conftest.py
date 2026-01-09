"""
conftest.py - Shared pytest fixtures and configuration for task manager tests.

This file contains fixtures that are available to all test files.
"""

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from main import app
from app.database import get_db


@pytest.fixture(name="session")
def session_fixture():
    """
    Create a fresh in-memory SQLite database for each test.

    This ensures test isolation - each test starts with a clean database.
    """
    # Use in-memory SQLite database for testing
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    # Create all tables
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session


@pytest.fixture(name="client")
def client_fixture(session: Session):
    """
    Provides a TestClient with dependency override for database session.

    The test database (SQLite in-memory) is used instead of the production PostgreSQL database.
    """

    def get_session_override():
        return session

    app.dependency_overrides[get_db] = get_session_override

    client = TestClient(app)
    yield client

    app.dependency_overrides.clear()


@pytest.fixture
def sample_task_data():
    """
    Provides sample task data for testing.

    Returns:
        dict: A dictionary with sample task fields
    """
    return {
        "title": "Sample Task",
        "description": "This is a sample task for testing"
    }


@pytest.fixture
def sample_task_minimal():
    """
    Provides minimal task data (only required fields).

    Returns:
        dict: A dictionary with only the title field
    """
    return {
        "title": "Minimal Task"
    }


@pytest.fixture
def created_task(client, sample_task_data):
    """
    Creates a task and returns its data including the ID.

    This is useful for tests that need an existing task to work with.

    Usage in tests:
        def test_something(created_task):
            task_id = created_task["id"]
            # ... use the task in your test
    """
    response = client.post("/tasks/", json=sample_task_data)
    return response.json()


@pytest.fixture
def multiple_tasks(client):
    """
    Creates multiple test tasks and returns their data.

    Returns:
        list: List of created task dictionaries
    """
    tasks_data = [
        {"title": "Task 1", "description": "First task"},
        {"title": "Task 2", "description": "Second task"},
        {"title": "Task 3", "description": "Third task"},
        {"title": "Task 4"},  # Without description
        {"title": "Task 5", "description": "Fifth task"},
    ]

    created = []
    for task in tasks_data:
        response = client.post("/tasks/", json=task)
        created.append(response.json())

    return created


# Configuration for pytest
def pytest_configure(config):
    """
    Custom pytest configuration.

    Add custom markers here.
    """
    config.addinivalue_line(
        "markers", "slow: marks tests as slow (deselect with '-m \"not slow\"')"
    )
    config.addinivalue_line(
        "markers", "integration: marks tests as integration tests"
    )
