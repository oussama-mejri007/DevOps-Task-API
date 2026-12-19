
from fastapi.testclient import TestClient
from app.main import app, tasks

client = TestClient(app)

def setup_function():
    tasks.clear()

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Task Management API"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_create_task():
    response = client.post("/tasks", json={
        "title": "Learn DevOps",
        "description": "Build my first project",
        "completed": False
    })
    assert response.status_code == 201
    assert response.json()["title"] == "Learn DevOps"

def test_get_tasks():
    client.post("/tasks", json={"title": "Task 1"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert len(response.json()) == 1

def test_get_task():
    created = client.post("/tasks", json={"title": "Task 1"})
    task_id = created.json()["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200

def test_update_task():
    created = client.post("/tasks", json={"title": "Old task"})
    task_id = created.json()["id"]
    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Updated task", "completed": True}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated task"

def test_delete_task():
    created = client.post("/tasks", json={"title": "Task"})
    task_id = created.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert client.get(f"/tasks/{task_id}").status_code == 404

def test_task_not_found():
    response = client.get("/tasks/999")
    assert response.status_code == 404
