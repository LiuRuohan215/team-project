"""Team collaboration API: users and comments (initial version).

Authored by: 刘偌晗 (team collaboration & QA owner)
Module: M01 - team collaboration
"""

from flask import Blueprint, jsonify, request

from .models import Comment, Task, User, db

collab_bp = Blueprint("collab", __name__, url_prefix="/api")


@collab_bp.route("/users", methods=["GET"])
def list_users():
    """Return all team members."""
    users = User.query.order_by(User.id).all()
    return jsonify({"users": [u.to_dict() for u in users]})


@collab_bp.route("/tasks/<int:task_id>/comments", methods=["GET"])
def list_comments(task_id):
    """Return all comments for a task, oldest first."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    comments = (
        Comment.query.filter_by(task_id=task_id).order_by(Comment.created_at).all()
    )
    return jsonify({"comments": [c.to_dict() for c in comments]})


@collab_bp.route("/tasks/<int:task_id>/comments", methods=["POST"])
def create_comment(task_id):
    """Post a comment on a task."""
    task = db.session.get(Task, task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    payload = request.get_json(silent=True) or {}
    body = (payload.get("body") or "").strip()
    author_id = payload.get("author_id")
    if not body:
        return jsonify({"error": "comment body is required"}), 400
    if author_id is None:
        return jsonify({"error": "author_id is required and must exist"}), 400
    author = db.session.get(User, author_id)
    if author is None:
        return jsonify({"error": "author_id is required and must exist"}), 400

    comment = Comment(task_id=task_id, author_id=author_id, body=body)
    db.session.add(comment)
    db.session.commit()
    return jsonify(comment.to_dict()), 201
