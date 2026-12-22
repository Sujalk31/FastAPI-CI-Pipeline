from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


# Test health endpoint
def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


# Test GET all tasks
def test_get_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# Test GET invalid task
def test_task_not_found():
    response = client.get("/tasks/99999")

    assert response.status_code == 404


# Test POST task
def test_create_task():
    response = client.post("/tasks", json={"title": "Learn GitHub Actions"})

    assert response.status_code == 200
    assert response.json()["title"] == "Learn GitHub Actions"
    assert response.json()["completed"] is False
