from fastapi.testclient import TestClient
import pytest
import app.main as main
from app.main import Task

TASK_1 = {
    "title": "task1",
    "description": "desc1",
    "due_date": "2026-04-30",
    "completed": True,
}
TASK_2 = {
    "title": "task2",
    "description": "desc2",
    "due_date": "2026-04-10",
    "completed": False,
}
UPDATED_TASK = {
    "title": "updated task1",
    "description": "updated desc 1",
    "due_date": "2026-04-10",
    "completed": True,
}
NONEXISTENT_ID = 100
TASK_PROPERTIES = ["title", "description", "due_date"]


@pytest.fixture
def setup_tasks():
    def _setup(tasks):
        main.tasks.clear()
        for i, task in enumerate(tasks, start=1):
            main.tasks[i] = Task(id=i, **task)
        main.last_id = len(tasks)
        return TestClient(main.app)

    yield _setup
    main.tasks.clear()


def test_root(setup_tasks):
    client = setup_tasks([])
    response = client.get("/")
    data = response.json()
    assert response.status_code == 200
    assert data == {"message": "Task App"}


def test_get_tasks(setup_tasks):
    client = setup_tasks([TASK_1, TASK_2])
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    for i, task in enumerate([TASK_1, TASK_2]):
        for p in TASK_PROPERTIES:
            assert data[i][p] == task[p]


def test_get_tasks_filter_by_completed(setup_tasks):
    client = setup_tasks([TASK_1, TASK_2])
    response = client.get("/tasks?completed=true")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    for task in data:
        assert task["completed"] is True


def test_get_task(setup_tasks):
    client = setup_tasks([TASK_1])
    response = client.get("/tasks/1")
    data = response.json()
    assert response.status_code == 200
    assert data["id"] == 1
    assert data["title"] == TASK_1["title"]


def test_get_task_not_found(setup_tasks):
    client = setup_tasks([])
    response = client.get(f"/tasks/{NONEXISTENT_ID}")
    assert response.status_code == 404


def test_get_task_invalid_input(setup_tasks):
    client = setup_tasks([])
    response = client.get("/tasks/abc")
    assert response.status_code == 422


def test_create_task(setup_tasks):
    client = setup_tasks([TASK_1])
    response = client.post("/tasks", json=TASK_2)
    data = response.json()
    assert response.status_code == 201
    assert data["id"] == 2
    for p in TASK_PROPERTIES:
        assert data[p] == TASK_2[p]


def test_update_task(setup_tasks):
    client = setup_tasks([TASK_1])
    response = client.put("/tasks/1", json=UPDATED_TASK)
    data = response.json()
    assert response.status_code == 200
    for p in TASK_PROPERTIES:
        assert data[p] == UPDATED_TASK[p]


def test_update_task_not_found(setup_tasks):
    client = setup_tasks([])
    response = client.put(f"/tasks/{NONEXISTENT_ID}", json=UPDATED_TASK)
    assert response.status_code == 404


def test_delete_task(setup_tasks):
    client = setup_tasks([TASK_1])
    response = client.delete("/tasks/1")
    assert response.status_code == 204


def test_delete_task_not_found(setup_tasks):
    client = setup_tasks([])
    response = client.delete(f"/tasks/{NONEXISTENT_ID}")
    assert response.status_code == 404
