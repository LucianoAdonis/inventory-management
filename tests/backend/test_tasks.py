"""
Tests for tasks API endpoints.
"""
import pytest

import main


@pytest.fixture(autouse=True)
def reset_tasks():
    """Tasks are module-level state; isolate each test."""
    main.tasks.clear()
    main.task_counter = 0
    yield
    main.tasks.clear()
    main.task_counter = 0


def make_task(client, **overrides):
    """Create a task through the API and return the response."""
    payload = {"title": "Review Q4 inventory", "priority": "high", "dueDate": "2025-10-08"}
    payload.update(overrides)
    return client.post("/api/tasks", json=payload)


class TestTasksEndpoints:
    """Test suite for task-related endpoints."""

    def test_get_all_tasks_empty(self, client):
        """Test that no tasks exist before any are created."""
        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert response.json() == []

    def test_create_task(self, client):
        """Test creating a task returns 201 and the client's field names."""
        response = make_task(client)
        assert response.status_code == 201

        task = response.json()
        assert task == {
            "id": "TASK-1",
            "title": "Review Q4 inventory",
            "priority": "high",
            "dueDate": "2025-10-08",
            "status": "pending",
        }

    def test_task_id_is_string(self, client):
        """Test API task ids are strings so they never collide with the client's integer mock ids."""
        task = make_task(client).json()
        assert isinstance(task["id"], str)
        assert not task["id"].isdigit()

    def test_create_task_strips_title(self, client):
        """Test that surrounding whitespace is removed from the title."""
        response = make_task(client, title="  Approve orders  ")
        assert response.status_code == 201
        assert response.json()["title"] == "Approve orders"

    def test_create_task_default_priority(self, client):
        """Test that priority defaults to medium when omitted."""
        response = client.post("/api/tasks", json={"title": "No priority", "dueDate": "2025-10-08"})
        assert response.status_code == 201
        assert response.json()["priority"] == "medium"

    @pytest.mark.parametrize("priority", ["high", "medium", "low"])
    def test_create_task_valid_priorities(self, client, priority):
        """Test each priority the client offers is accepted."""
        response = make_task(client, priority=priority)
        assert response.status_code == 201
        assert response.json()["priority"] == priority

    def test_get_tasks_newest_first(self, client):
        """Test that tasks are listed newest first."""
        make_task(client, title="First")
        make_task(client, title="Second")

        response = client.get("/api/tasks")
        assert response.status_code == 200
        assert [t["title"] for t in response.json()] == ["Second", "First"]

    @pytest.mark.parametrize("title", ["", "   "])
    def test_create_task_blank_title(self, client, title):
        """Test that an empty or whitespace-only title is rejected."""
        response = make_task(client, title=title)
        assert response.status_code == 422
        assert main.tasks == []

    def test_create_task_missing_title(self, client):
        """Test that a title is required."""
        response = client.post("/api/tasks", json={"priority": "low", "dueDate": "2025-10-08"})
        assert response.status_code == 422

    @pytest.mark.parametrize("priority", ["urgent", "High", ""])
    def test_create_task_invalid_priority(self, client, priority):
        """Test that priorities outside high/medium/low are rejected."""
        response = make_task(client, priority=priority)
        assert response.status_code == 422

    @pytest.mark.parametrize("due_date", ["10/08/2025", "2025-13-01", "tomorrow", ""])
    def test_create_task_invalid_due_date(self, client, due_date):
        """Test that the due date must be YYYY-MM-DD."""
        response = make_task(client, dueDate=due_date)
        assert response.status_code == 422

    def test_create_task_missing_due_date(self, client):
        """Test that a due date is required."""
        response = client.post("/api/tasks", json={"title": "No date", "priority": "low"})
        assert response.status_code == 422

    def test_delete_task(self, client):
        """Test deleting a task removes it from the list."""
        task_id = make_task(client).json()["id"]

        response = client.delete(f"/api/tasks/{task_id}")
        # The API returns the removed task so the client can confirm what was deleted
        assert response.status_code == 200
        assert response.json()["id"] == task_id

        assert client.get("/api/tasks").json() == []

    def test_delete_nonexistent_task(self, client):
        """Test deleting a task that doesn't exist."""
        response = client.delete("/api/tasks/TASK-999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()

    def test_delete_task_twice(self, client):
        """Test that a deleted task can't be deleted again."""
        task_id = make_task(client).json()["id"]
        assert client.delete(f"/api/tasks/{task_id}").status_code == 200
        assert client.delete(f"/api/tasks/{task_id}").status_code == 404

    def test_toggle_task(self, client):
        """Test toggling a pending task marks it completed."""
        task_id = make_task(client).json()["id"]

        response = client.patch(f"/api/tasks/{task_id}")
        assert response.status_code == 200

        task = response.json()
        assert task["id"] == task_id
        assert task["status"] == "completed"

    def test_toggle_task_twice(self, client):
        """Test toggling twice returns the task to pending."""
        task_id = make_task(client).json()["id"]

        assert client.patch(f"/api/tasks/{task_id}").json()["status"] == "completed"
        assert client.patch(f"/api/tasks/{task_id}").json()["status"] == "pending"

    def test_toggle_task_persists(self, client):
        """Test that the toggled status is visible in the task list."""
        task_id = make_task(client).json()["id"]
        client.patch(f"/api/tasks/{task_id}")

        tasks = client.get("/api/tasks").json()
        assert tasks[0]["status"] == "completed"

    def test_toggle_nonexistent_task(self, client):
        """Test toggling a task that doesn't exist."""
        response = client.patch("/api/tasks/TASK-999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
