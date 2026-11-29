"""Integration tests for the team collaboration API (users + comments).

Authored by: 刘偌晗 (QA owner)
Module: M04 - software testing
"""

import json


def test_list_users(client):
    resp = client.get("/api/users")
    assert resp.status_code == 200
    users = resp.get_json()["users"]
    assert len(users) == 4
    names = {u["username"] for u in users}
    assert {"dianadyf", "ashore268", "recall-dhm", "liuruohan215"} <= names


def test_list_comments_for_task(client):
    resp = client.get("/api/tasks/1/comments")
    assert resp.status_code == 200
    comments = resp.get_json()["comments"]
    assert len(comments) >= 1
    for comment in comments:
        assert comment["task_id"] == 1
        assert "author" in comment


def test_list_comments_for_missing_task(client):
    resp = client.get("/api/tasks/9999/comments")
    assert resp.status_code == 404


def test_post_comment(client):
    payload = {"body": "This looks great!", "author_id": 2}
    resp = client.post(
        "/api/tasks/4/comments",
        data=json.dumps(payload),
        content_type="application/json",
    )
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["body"] == "This looks great!"
    assert data["author"]["id"] == 2
    # Comment count on the task should now include the new comment.
    task = client.get("/api/tasks/4").get_json()
    assert task["comment_count"] >= 1


def test_post_comment_requires_body(client):
    resp = client.post(
        "/api/tasks/4/comments",
        data=json.dumps({"author_id": 1}),
        content_type="application/json",
    )
    assert resp.status_code == 400


def test_post_comment_requires_author(client):
    resp = client.post(
        "/api/tasks/4/comments",
        data=json.dumps({"body": "hello"}),
        content_type="application/json",
    )
    assert resp.status_code == 400


def test_post_comment_on_missing_task(client):
    resp = client.post(
        "/api/tasks/9999/comments",
        data=json.dumps({"body": "hi", "author_id": 1}),
        content_type="application/json",
    )
    assert resp.status_code == 404
