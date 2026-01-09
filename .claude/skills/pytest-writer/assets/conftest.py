"""
conftest.py - Shared pytest fixtures and configuration

This file contains fixtures that are available to all test files.
Place it in your tests/ directory.
"""

import pytest
from fastapi.testclient import TestClient
from main import app  # Import your FastAPI app


@pytest.fixture
def client():
    """
    Provides a TestClient for making requests to the FastAPI app.

    Usage in tests:
        def test_something(client):
            response = client.get("/endpoint")
            assert response.status_code == 200
    """
    return TestClient(app)


@pytest.fixture
def sample_item_data():
    """
    Provides sample item data for testing.

    Returns:
        dict: A dictionary with sample item fields
    """
    return {
        "name": "Test Item",
        "description": "Test Description",
        "price": 19.99,
        "in_stock": True
    }


@pytest.fixture
def created_item(client, sample_item_data):
    """
    Creates an item and returns its data including the ID.

    This is useful for tests that need an existing item to work with.

    Usage in tests:
        def test_something(created_item):
            item_id = created_item["id"]
            # ... use the item in your test
    """
    response = client.post("/items/", json=sample_item_data)
    return response.json()


@pytest.fixture
def multiple_items(client):
    """
    Creates multiple test items and returns their data.

    Returns:
        list: List of created item dictionaries
    """
    items = [
        {"name": "Item 1", "price": 10.0, "in_stock": True},
        {"name": "Item 2", "price": 20.0, "in_stock": False},
        {"name": "Item 3", "price": 30.0, "in_stock": True},
    ]

    created = []
    for item in items:
        response = client.post("/items/", json=item)
        created.append(response.json())

    return created


@pytest.fixture(autouse=True)
def reset_database():
    """
    Resets the database before each test.

    This ensures test isolation - each test starts with a clean state.
    Adjust this based on your database setup.

    For in-memory storage (like the example fastapi_crud app):
    """
    from main import items_db, next_id
    items_db.clear()
    # Note: Resetting next_id requires modifying it as a global
    # You may need to adjust this based on your app structure

    yield  # Test runs here

    # Cleanup after test if needed
    items_db.clear()


# Database fixtures (uncomment and customize if using a real database)

# @pytest.fixture
# def db_session():
#     """
#     Provides a database session for tests.
#
#     Setup: Creates test database tables
#     Teardown: Drops test database tables
#     """
#     from database import Base, engine, TestingSessionLocal
#
#     # Create tables
#     Base.metadata.create_all(bind=engine)
#
#     # Provide session
#     db = TestingSessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
#
#     # Drop tables
#     Base.metadata.drop_all(bind=engine)


# @pytest.fixture
# def override_get_db(db_session):
#     """
#     Overrides the get_db dependency to use test database.
#
#     Usage: Include this fixture in tests that use database
#     """
#     from main import app, get_db
#
#     def _override_get_db():
#         try:
#             yield db_session
#         finally:
#             pass
#
#     app.dependency_overrides[get_db] = _override_get_db
#     yield
#     app.dependency_overrides.clear()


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
