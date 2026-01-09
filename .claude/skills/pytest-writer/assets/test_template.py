"""
Template test file for FastAPI endpoints.

This template provides a basic structure for testing FastAPI applications with pytest.
Customize the tests based on your specific endpoints and requirements.
"""

import pytest
from fastapi.testclient import TestClient
from main import app  # Import your FastAPI app

# Initialize TestClient
client = TestClient(app)


class TestRootEndpoint:
    """Tests for the root endpoint"""

    def test_read_root(self):
        """Test GET / returns success"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data


class TestItemsEndpoints:
    """Tests for items CRUD endpoints"""

    def test_create_item_success(self):
        """Test creating a new item"""
        item_data = {
            "name": "Test Item",
            "description": "Test Description",
            "price": 10.99,
            "in_stock": True
        }
        response = client.post("/items/", json=item_data)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == item_data["name"]
        assert data["price"] == item_data["price"]
        assert "id" in data
        assert "created_at" in data

    def test_create_item_validation_error(self):
        """Test creating item with invalid data fails"""
        invalid_data = {"name": "Test"}  # Missing required fields
        response = client.post("/items/", json=invalid_data)
        assert response.status_code == 422

    def test_get_all_items(self):
        """Test retrieving all items"""
        response = client.get("/items/")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    def test_get_item_by_id(self, sample_item_id):
        """Test retrieving a specific item by ID"""
        response = client.get(f"/items/{sample_item_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == sample_item_id

    def test_get_nonexistent_item(self):
        """Test getting item that doesn't exist returns 404"""
        response = client.get("/items/99999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_update_item(self, sample_item_id):
        """Test updating an existing item"""
        update_data = {
            "name": "Updated Name",
            "price": 15.99
        }
        response = client.put(f"/items/{sample_item_id}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == update_data["name"]
        assert data["price"] == update_data["price"]

    def test_update_nonexistent_item(self):
        """Test updating item that doesn't exist returns 404"""
        update_data = {"name": "Updated"}
        response = client.put("/items/99999", json=update_data)
        assert response.status_code == 404

    def test_delete_item(self):
        """Test deleting an item"""
        # Create an item first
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

    def test_delete_nonexistent_item(self):
        """Test deleting item that doesn't exist returns 404"""
        response = client.delete("/items/99999")
        assert response.status_code == 404


class TestPaginationAndFiltering:
    """Tests for pagination and filtering features"""

    def test_pagination_with_limit(self):
        """Test getting items with limit parameter"""
        response = client.get("/items/?limit=5")
        assert response.status_code == 200
        items = response.json()
        assert len(items) <= 5

    def test_pagination_with_skip(self):
        """Test getting items with skip parameter"""
        response = client.get("/items/?skip=2")
        assert response.status_code == 200


class TestHealthCheck:
    """Tests for health check endpoints"""

    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


# Fixtures

@pytest.fixture
def sample_item_id():
    """Create a sample item and return its ID for testing"""
    item_data = {
        "name": "Sample Item",
        "description": "Sample Description",
        "price": 12.99,
        "in_stock": True
    }
    response = client.post("/items/", json=item_data)
    return response.json()["id"]


@pytest.fixture
def sample_item_data():
    """Return sample item data for testing"""
    return {
        "name": "Test Item",
        "description": "Test Description",
        "price": 19.99,
        "in_stock": True
    }
