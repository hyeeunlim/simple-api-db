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
NONEXISTENT_ID = 999
TASK_PROPERTIES = ["title", "description", "due_date"]


def create_task(client, task):
    return client.post("/tasks", json=task)


def test_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Task App"}


def test_get_tasks(client):
    create_task(client, TASK_1)
    create_task(client, TASK_2)
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    for i, task in enumerate([TASK_1, TASK_2]):
        for p in TASK_PROPERTIES:
            assert data[i][p] == task[p]


def test_get_tasks_filter_by_completed(client):
    create_task(client, TASK_1)
    create_task(client, TASK_2)
    response = client.get("/tasks?completed=true")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["completed"] is True


def test_get_task(client):
    res = create_task(client, TASK_1)
    task_id = res.json()["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == TASK_1["title"]


def test_get_task_not_found(client):
    response = client.get(f"/tasks/{NONEXISTENT_ID}")
    assert response.status_code == 404


def test_get_task_invalid_input(client):
    response = client.get("/tasks/abc")
    assert response.status_code == 422


def test_create_task(client):
    response = create_task(client, TASK_1)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    for p in TASK_PROPERTIES:
        assert data[p] == TASK_1[p]


def test_update_task(client):
    res = create_task(client, TASK_1)
    task_id = res.json()["id"]
    response = client.put(f"/tasks/{task_id}", json=UPDATED_TASK)
    assert response.status_code == 200
    data = response.json()
    for p in TASK_PROPERTIES:
        assert data[p] == UPDATED_TASK[p]


def test_update_task_not_found(client):
    response = client.put(f"/tasks/{NONEXISTENT_ID}", json=UPDATED_TASK)
    assert response.status_code == 404


def test_delete_task(client):
    res = create_task(client, TASK_1)
    task_id = res.json()["id"]
    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 204


def test_delete_task_not_found(client):
    response = client.delete(f"/tasks/{NONEXISTENT_ID}")
    assert response.status_code == 404
