"""Task workflow API: CRUD, status transitions, filtering and assignment.

Authored by: 关童心 (backend API / task flow owner)
Module: M01 - task flow (backend logic)
"""

from datetime import datetime

from flask import Blueprint, jsonify, request

from .models import Task, User, db

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api")


def _task_from_payload(payload, task=None):
    """Build or update a Task instance from a JSON payload."""
    if task is None:
        task = Task()
        task.title = (payload.get("title") or "").strip()
    if "title" in payload:
        task.title = (payload.get("title") or "").strip()
    if "description" in payload:
        task.description = (payload.get("description") or "").strip()
    if "status" in payload:
        status = payload["status"]
        if status not in Task.STATUSES:
            raise ValueError(f"status must be one of {Task.STATUSES}")
        task.status = status
    if "priority" in payload:
        priority = payload["priority"]
        if priority not in Task.PRIORITIES:
            raise ValueError(f"priority must be one of {Task.PRIORITIES}")
        task.priority = priority
    if "due_date" in payload:
        raw = payload["due_date"]
        task.due_date = (
            datetime.strptime(raw, "%Y-%m-%d").date()
            if raw
            else None
        )
    if "assignee_id" in payload:
        assignee_id = payload["assignee_id"]
        if assignee_id is not None:
            assignee = db.session.get(User, assignee_id)
            if assignee is None:
                raise ValueError(f"assignee_id {assignee_id} does not exist")
            task.assignee_id = assignee_id
        else:
            task.assignee_id = None
    return task


@tasks_bp.route("/tasks", methods=["GET"])
def list_tasks():
    """List tasks, optionally filtered by status / priority / assignee_id."""
    query = Task.query
    status = request.args.get("status")
    priority = request.args.get("priority")
    assignee_id = request.args.get("assignee_id")

    if status:
        if status not in Task.STATUSES:
            return jsonify({"error": f"invalid status {status}"}), 400
        query = query.filter_by(status=status)
    if priority:
        if priority not in Task.PRIORITIES:
            return jsonify({"error": f"invalid priority {priority}"}), 400
        query = query.filter_by(priority=priority)
    if assignee_id:
        try:
            query = query.filter_by(assignee_id=int(assignee_id))
        except ValueError:
            return jsonify({"error": "assignee_id must be an integer"}), 400

    tasks = query.order_by(Task.created_at.desc()).all()
    return jsonify({"tasks": [t.to_dict() for t in tasks]})


@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    """Create a new task."""
    payload = request.get_json(silent=True) or {}
    if not (payload.get("title") or "").strip():
        return jsonify({"error": "title is required"}), 400
    try:
        task = _task_from_payload(payload)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201


@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Return a single task by id."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """Update editable fields of an existing task."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    payload = request.get_json(silent=True) or {}
    try:
        task = _task_from_payload(payload, task)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    db.session.commit()
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete a task and all its comments."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    db.session.delete(task)
    db.session.commit()
    return jsonify({"ok": True})


@tasks_bp.route("/tasks/<int:task_id>/move", methods=["POST"])
def move_task(task_id):
    """Transition a task between todo / in_progress / done."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    payload = request.get_json(silent=True) or {}
    target = payload.get("status")
    if target not in Task.STATUSES:
        return jsonify({"error": f"status must be one of {Task.STATUSES}"}), 400
    task.status = target
    db.session.commit()
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/<int:task_id>/assign", methods=["PUT"])
def assign_task(task_id):
    """Assign a task to a team member (or unassign with null)."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    payload = request.get_json(silent=True) or {}
    assignee_id = payload.get("assignee_id")
    if assignee_id is not None:
        user = db.session.get(User, assignee_id)
        if user is None:
            return jsonify({"error": "assignee does not exist"}), 400
    task.assignee_id = assignee_id
    db.session.commit()
    return jsonify(task.to_dict())
