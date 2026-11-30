"""Integration tests for the task workflow API.

Authored by: 刘偌晗 (QA owner)
Module: M04 - software testing
"""

import json


def _post_task(client, title="New task", priority="medium", status=None):
    payload = {"title": title, "priority": priority}
    if status:
        payload["status"] = status
    return client.post("/api/tasks", data=json.dumps(payload), content_type="application/json")


def test_create_task(client):
    resp = _post_task(client, title="Set up CI pipeline", priority="high")
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["title"] == "Set up CI pipeline"
    assert data["priority"] == "high"
    assert data["status"] == "todo"
    assert data["assignee"] is None


def test_create_task_requires_title(client):
    resp = client.post(
        "/api/tasks", data=json.dumps({"priority": "low"}), content_type="application/json"
    )
    assert resp.status_code == 400
    assert "title" in resp.get_json()["error"]


def test_create_task_rejects_bad_status(client):
    resp = _post_task(client, title="Bad", status="blocked")
    assert resp.status_code == 400


def test_list_tasks(client):
    resp = client.get("/api/tasks")
    assert resp.status_code == 200
    tasks = resp.get_json()["tasks"]
    assert len(tasks) == 6  # seeded data


def test_list_tasks_filter_by_status(client):
    resp = client.get("/api/tasks?status=todo")
    assert resp.status_code == 200
    tasks = resp.get_json()["tasks"]
    assert len(tasks) > 0
    assert all(t["status"] == "todo" for t in tasks)


def test_list_tasks_filter_by_priority(client):
    resp = client.get("/api/tasks?priority=high")
    assert resp.status_code == 200
    tasks = resp.get_json()["tasks"]
    assert all(t["priority"] == "high" for t in tasks)


def test_get_task(client):
    resp = client.get("/api/tasks/1")
    assert resp.status_code == 200
    assert resp.get_json()["id"] == 1


def test_get_missing_task_returns_404(client):
    resp = client.get("/api/tasks/9999")
    assert resp.status_code == 404


def test_update_task(client):
    resp = client.put(
        "/api/tasks/1",
        data=json.dumps({"description": "Updated description"}),
        content_type="application/json",
    )
    assert resp.status_code == 200
    assert resp.get_json()["description"] == "Updated description"


def test_move_task_status(client):
    resp = client.post(
        "/api/tasks/5/move",
        data=json.dumps({"status": "in_progress"}),
        content_type="application/json",
    )
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "in_progress"


def test_move_task_rejects_invalid_status(client):
    resp = client.post(
        "/api/tasks/5/move",
        data=json.dumps({"status": "archived"}),
        content_type="application/json",
    )
    assert resp.status_code == 400


def test_assign_task(client):
    resp = client.put(
        "/api/tasks/5",
        data=json.dumps({"assignee_id": 2}),
        content_type="application/json",
    )
    assert resp.status_code == 200
    assert resp.get_json()["assignee"]["username"] == "ashore268"


def test_assign_missing_user_returns_400(client):
    resp = client.put(
        "/api/tasks/5",
        data=json.dumps({"assignee_id": 999}),
        content_type="application/json",
    )
    assert resp.status_code == 400


def test_delete_task(client):
    resp = client.delete("/api/tasks/6")
    assert resp.status_code == 200
    assert client.get("/api/tasks/6").status_code == 404


def test_health_endpoint(client):
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"
