"""
test_tasks.py - Comprehensive tests for task management API endpoints.

Tests cover all CRUD operations: Create, Read, Update, Delete
"""

import pytest
from fastapi.testclient import TestClient


class TestRootEndpoint:
    """Tests for the root endpoint"""

    def test_read_root(self, client: TestClient):
        """Test GET / returns welcome message"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "Task Manager" in data["message"]


class TestCreateTask:
    """Tests for POST /tasks/ - Creating new tasks"""

    def test_create_task_with_all_fields(self, client: TestClient):
        """Test creating a task with title and description"""
        task_data = {
            "title": "Complete Assignment",
            "description": "Finish the FastAPI CRUD assignment"
        }
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert "id" in data
        assert isinstance(data["id"], int)

    def test_create_task_with_only_title(self, client: TestClient):
        """Test creating a task with only required field (title)"""
        task_data = {"title": "Simple Task"}
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] is None
        assert "id" in data

    def test_create_task_missing_title(self, client: TestClient):
        """Test creating task without required title field fails"""
        task_data = {"description": "No title provided"}
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 422  # Validation error

    def test_create_task_empty_title(self, client: TestClient):
        """Test creating task with empty title fails"""
        task_data = {"title": ""}
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 422  # Validation error

    def test_create_task_with_null_description(self, client: TestClient):
        """Test creating task with explicit null description"""
        task_data = {"title": "Task with null description", "description": None}
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 201
        data = response.json()
        assert data["description"] is None

    def test_create_task_with_long_title(self, client: TestClient):
        """Test creating task with long title"""
        task_data = {
            "title": "A" * 255,  # Max length
            "description": "Testing with maximum title length"
        }
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 201

    def test_create_task_with_long_description(self, client: TestClient):
        """Test creating task with long description"""
        task_data = {
            "title": "Task with long description",
            "description": "B" * 1000  # Max length
        }
        response = client.post("/tasks/", json=task_data)

        assert response.status_code == 201


class TestReadTasks:
    """Tests for GET /tasks/ - Retrieving all tasks"""

    def test_get_all_tasks_empty(self, client: TestClient):
        """Test getting tasks when database is empty"""
        response = client.get("/tasks/")

        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) == 0

    def test_get_all_tasks_with_data(self, client: TestClient, multiple_tasks):
        """Test getting all tasks when tasks exist"""
        response = client.get("/tasks/")

        assert response.status_code == 200
        tasks = response.json()
        assert isinstance(tasks, list)
        assert len(tasks) == 5
        assert all("id" in task for task in tasks)
        assert all("title" in task for task in tasks)

    def test_get_tasks_with_pagination_skip(self, client: TestClient, multiple_tasks):
        """Test pagination with skip parameter"""
        response = client.get("/tasks/?skip=2")

        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 3  # 5 tasks - 2 skipped = 3

    def test_get_tasks_with_pagination_limit(self, client: TestClient, multiple_tasks):
        """Test pagination with limit parameter"""
        response = client.get("/tasks/?limit=3")

        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 3

    def test_get_tasks_with_skip_and_limit(self, client: TestClient, multiple_tasks):
        """Test pagination with both skip and limit"""
        response = client.get("/tasks/?skip=1&limit=2")

        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 2

    def test_get_tasks_skip_all(self, client: TestClient, multiple_tasks):
        """Test skipping all available tasks"""
        response = client.get("/tasks/?skip=10")

        assert response.status_code == 200
        tasks = response.json()
        assert len(tasks) == 0


class TestReadSingleTask:
    """Tests for GET /tasks/{task_id} - Retrieving a specific task"""

    def test_get_task_by_id(self, client: TestClient, created_task):
        """Test retrieving a specific task by its ID"""
        task_id = created_task["id"]
        response = client.get(f"/tasks/{task_id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == created_task["title"]
        assert data["description"] == created_task["description"]

    def test_get_nonexistent_task(self, client: TestClient):
        """Test getting task that doesn't exist returns 404"""
        response = client.get("/tasks/99999")

        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_get_task_with_negative_id(self, client: TestClient):
        """Test getting task with negative ID"""
        response = client.get("/tasks/-1")

        assert response.status_code == 404

    def test_get_task_with_invalid_id(self, client: TestClient):
        """Test getting task with invalid ID format"""
        response = client.get("/tasks/invalid")

        assert response.status_code == 422  # Validation error


class TestUpdateTask:
    """Tests for PUT /tasks/{task_id} - Updating tasks"""

    def test_update_task_title_only(self, client: TestClient, created_task):
        """Test updating only the title of a task"""
        task_id = created_task["id"]
        update_data = {"title": "Updated Title"}

        response = client.put(f"/tasks/{task_id}", json=update_data)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == "Updated Title"
        assert data["description"] == created_task["description"]  # Unchanged

    def test_update_task_description_only(self, client: TestClient, created_task):
        """Test updating only the description of a task"""
        task_id = created_task["id"]
        update_data = {"description": "Updated Description"}

        response = client.put(f"/tasks/{task_id}", json=update_data)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == created_task["title"]  # Unchanged
        assert data["description"] == "Updated Description"

    def test_update_task_both_fields(self, client: TestClient, created_task):
        """Test updating both title and description"""
        task_id = created_task["id"]
        update_data = {
            "title": "Completely New Title",
            "description": "Completely New Description"
        }

        response = client.put(f"/tasks/{task_id}", json=update_data)

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == update_data["title"]
        assert data["description"] == update_data["description"]

    def test_update_task_clear_description(self, client: TestClient, created_task):
        """Test clearing task description by setting it to null"""
        task_id = created_task["id"]
        update_data = {"description": None}

        response = client.put(f"/tasks/{task_id}", json=update_data)

        assert response.status_code == 200
        data = response.json()
        assert data["description"] is None

    def test_update_task_empty_payload(self, client: TestClient, created_task):
        """Test updating task with empty payload (no changes)"""
        task_id = created_task["id"]
        update_data = {}

        response = client.put(f"/tasks/{task_id}", json=update_data)

        assert response.status_code == 200
        data = response.json()
        # Task should remain unchanged
        assert data["title"] == created_task["title"]
        assert data["description"] == created_task["description"]

    def test_update_nonexistent_task(self, client: TestClient):
        """Test updating task that doesn't exist returns 404"""
        update_data = {"title": "Updated Title"}
        response = client.put("/tasks/99999", json=update_data)

        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_update_task_verify_persistence(self, client: TestClient, created_task):
        """Test that updates persist when retrieving the task again"""
        task_id = created_task["id"]
        update_data = {"title": "Persistent Update"}

        # Update the task
        client.put(f"/tasks/{task_id}", json=update_data)

        # Retrieve and verify
        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["title"] == "Persistent Update"


class TestDeleteTask:
    """Tests for DELETE /tasks/{task_id} - Deleting tasks"""

    def test_delete_task(self, client: TestClient, created_task):
        """Test successfully deleting a task"""
        task_id = created_task["id"]

        response = client.delete(f"/tasks/{task_id}")

        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "deleted" in data["message"].lower()

    def test_delete_task_verify_removal(self, client: TestClient, created_task):
        """Test that deleted task cannot be retrieved"""
        task_id = created_task["id"]

        # Delete the task
        delete_response = client.delete(f"/tasks/{task_id}")
        assert delete_response.status_code == 200

        # Try to retrieve it
        get_response = client.get(f"/tasks/{task_id}")
        assert get_response.status_code == 404

    def test_delete_nonexistent_task(self, client: TestClient):
        """Test deleting task that doesn't exist returns 404"""
        response = client.delete("/tasks/99999")

        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_delete_task_twice(self, client: TestClient, created_task):
        """Test deleting the same task twice fails on second attempt"""
        task_id = created_task["id"]

        # First deletion
        first_response = client.delete(f"/tasks/{task_id}")
        assert first_response.status_code == 200

        # Second deletion
        second_response = client.delete(f"/tasks/{task_id}")
        assert second_response.status_code == 404

    def test_delete_task_verify_list(self, client: TestClient, multiple_tasks):
        """Test that deleting a task removes it from the list"""
        # Get initial count
        initial_response = client.get("/tasks/")
        initial_count = len(initial_response.json())

        # Delete one task
        task_id = multiple_tasks[0]["id"]
        client.delete(f"/tasks/{task_id}")

        # Verify count decreased
        final_response = client.get("/tasks/")
        final_count = len(final_response.json())
        assert final_count == initial_count - 1


class TestTaskLifecycle:
    """Integration tests for complete task lifecycle"""

    def test_complete_crud_lifecycle(self, client: TestClient):
        """Test complete CRUD lifecycle: Create -> Read -> Update -> Delete"""
        # Create
        create_data = {"title": "Lifecycle Task", "description": "Testing full lifecycle"}
        create_response = client.post("/tasks/", json=create_data)
        assert create_response.status_code == 201
        task_id = create_response.json()["id"]

        # Read
        read_response = client.get(f"/tasks/{task_id}")
        assert read_response.status_code == 200
        assert read_response.json()["title"] == "Lifecycle Task"

        # Update
        update_data = {"title": "Updated Lifecycle Task"}
        update_response = client.put(f"/tasks/{task_id}", json=update_data)
        assert update_response.status_code == 200
        assert update_response.json()["title"] == "Updated Lifecycle Task"

        # Delete
        delete_response = client.delete(f"/tasks/{task_id}")
        assert delete_response.status_code == 200

        # Verify deletion
        final_read = client.get(f"/tasks/{task_id}")
        assert final_read.status_code == 404

    def test_multiple_tasks_independence(self, client: TestClient):
        """Test that operations on one task don't affect others"""
        # Create two tasks
        task1_data = {"title": "Task 1"}
        task2_data = {"title": "Task 2"}

        task1 = client.post("/tasks/", json=task1_data).json()
        task2 = client.post("/tasks/", json=task2_data).json()

        # Update task1
        client.put(f"/tasks/{task1['id']}", json={"title": "Updated Task 1"})

        # Verify task2 is unchanged
        task2_response = client.get(f"/tasks/{task2['id']}")
        assert task2_response.json()["title"] == "Task 2"

        # Delete task1
        client.delete(f"/tasks/{task1['id']}")

        # Verify task2 still exists
        task2_response = client.get(f"/tasks/{task2['id']}")
        assert task2_response.status_code == 200
