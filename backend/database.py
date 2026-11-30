"""SQLite database initialisation and seed data.

Authored by: 杜钰霏 (database & data model owner)
Module: M01 - data layer design
"""

import os

from .models import Comment, Task, User, db


def init_db(app):
    """Create all tables and insert seed data on first run."""
    db.init_app(app)
    with app.app_context():
        db.create_all()
        # Seed team members if the users table is empty.
        if User.query.count() == 0:
            _seed_users()
        # Seed a few sample tasks if the tasks table is empty.
        if Task.query.count() == 0:
            _seed_tasks()


def _seed_users():
    members = [
        User(username="dianadyf", display_name="杜钰霏", email="dianadyf@example.com"),
        User(username="ashore268", display_name="关童心", email="ashore268@example.com"),
        User(username="recall-dhm", display_name="邓涵萌", email="recall-dhm@example.com"),
        User(username="liuruohan215", display_name="刘偌晗", email="liuruohan215@example.com"),
    ]
    db.session.add_all(members)
    db.session.commit()


def _seed_tasks():
    zhang = User.query.filter_by(username="dianadyf").first()
    li = User.query.filter_by(username="ashore268").first()
    wang = User.query.filter_by(username="recall-dhm").first()
    zhao = User.query.filter_by(username="liuruohan215").first()

    tasks = [
        Task(
            title="Design database schema",
            description="Create SQLAlchemy models for User, Task and Comment.",
            status="done",
            priority="high",
            assignee_id=zhang.id,
            due_date=_date("2026-11-28"),
        ),
        Task(
            title="Build task CRUD API",
            description="Implement Flask routes for create / read / update / delete tasks.",
            status="done",
            priority="high",
            assignee_id=li.id,
            due_date=_date("2026-11-29"),
        ),
        Task(
            title="Build kanban board UI",
            description="Vue.js three-column board with drag & drop between columns.",
            status="in_progress",
            priority="high",
            assignee_id=wang.id,
            due_date=_date("2026-11-30"),
        ),
        Task(
            title="Write API integration tests",
            description="Cover task workflow and comment workflow with pytest.",
            status="in_progress",
            priority="medium",
            assignee_id=zhao.id,
            due_date=_date("2026-11-30"),
        ),
        Task(
            title="Write project documentation",
            description="README, architecture, workflow and API docs.",
            status="todo",
            priority="medium",
            assignee_id=zhang.id,
            due_date=_date("2026-11-30"),
        ),
        Task(
            title="Final demo rehearsal",
            description="Prepare live demo and fix any remaining UI issues.",
            status="todo",
            priority="low",
            assignee_id=wang.id,
            due_date=_date("2026-12-02"),
        ),
    ]
    db.session.add_all(tasks)
    db.session.commit()

    db.session.add_all(
        [
            Comment(
                task_id=tasks[0].id,
                author_id=li.id,
                body="Schema looks good, comments table is enough for now.",
            ),
            Comment(
                task_id=tasks[0].id,
                author_id=zhang.id,
                body="Thanks, will add indexes before release.",
            ),
            Comment(
                task_id=tasks[2].id,
                author_id=wang.id,
                body="Board layout done, starting drag & drop today.",
            ),
        ]
    )
    db.session.commit()


def _date(value):
    from datetime import date

    year, month, day = (int(p) for p in value.split("-"))
    return date(year, month, day)
