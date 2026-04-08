from fastapi.testclient import TestClient
import pytest
import app.main as main
from app.main import Task


@pytest.fixture
def client():
    main.tasks.clear()
    main.tasks[1] = Task(id=1, title="task1", description="desc1")
    main.last_id = 1
    return TestClient(main.app)


def test_root(client):
    response = client.get("/")
    data = response.json()
    assert response.status_code == 200
    assert data == {"message": "Task App"}


def test_get_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["id"] == 1


def test_get_task(client):
    response = client.get("/tasks/1")
    data = response.json()
    assert response.status_code == 200
    assert data["id"] == 1
    assert data["title"] == "task1"


def test_get_task_not_found(client):
    response = client.get("/tasks/100")
    assert response.status_code == 404


def test_get_task_invalid_input(client):
    response = client.get("/tasks/abc")
    assert response.status_code == 422


def test_create_task(client):
    new_task = {"title": "task2", "description": "desc2"}
    response = client.post("/tasks", json=new_task)
    data = response.json()
    assert response.status_code == 201
    assert data["id"] == 2


def test_update_task(client):
    response = client.put(
        "/tasks/1", json={"title": "updated task1", "description": "updated desc 1"}
    )
    data = response.json()
    assert response.status_code == 200
    assert data["title"] == "updated task1"


def test_update_task_not_found(client):
    response = client.put(
        "/tasks/100", json={"title": "updated task1", "description": "updated desc 1"}
    )
    assert response.status_code == 404


def test_delete_task(client):
    response = client.delete("/tasks/1")
    assert response.status_code == 204


def test_delete_task_not_found(client):
    response = client.delete("/tasks/100")
    assert response.status_code == 404
