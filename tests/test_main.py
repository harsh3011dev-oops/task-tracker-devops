from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Task Tracker is running!"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_tasks():
    response = client.get("/tasks")

    assert response.status_code == 200

    data = response.json()

    assert "tasks" in data
    assert data["tasks"][0]["title"] == "Learn DevOps"