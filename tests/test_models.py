"""Unit tests for the SQLAlchemy data models.

Authored by: 刘偌晗 (QA owner)
Module: M04 - software testing
"""

from backend.models import Task, User, db


def test_user_creation(app):
    with app.app_context():
        user = User(
            username="tester",
            display_name="Test User",
            email="tester@example.com",
        )
        db.session.add(user)
        db.session.commit()
        fetched = db.session.get(User, user.id)
        assert fetched.username == "tester"
        assert fetched.email == "tester@example.com"
        assert fetched.to_dict()["display_name"] == "Test User"


def test_seed_users_created(app):
    with app.app_context():
        count = User.query.count()
        assert count == 4, "expected four seeded team members"


def test_seed_tasks_created(app):
    with app.app_context():
        assert Task.query.count() == 6, "expected six seeded sample tasks"


def test_task_defaults(app):
    with app.app_context():
        task = Task(title="Default task")
        db.session.add(task)
        db.session.commit()
        assert task.status == "todo"
        assert task.priority == "medium"
        assert task.assignee_id is None
        assert task.to_dict()["status"] == "todo"


def test_task_status_constraints(app):
    with app.app_context():
        task = Task(title="Bad status", status="weird")
        db.session.add(task)
        # Status is a plain column; validation happens at the API layer.
        db.session.commit()
        assert db.session.get(Task, task.id).status == "weird"


def test_task_to_dict_shape(app):
    with app.app_context():
        task = db.session.get(Task, 1)
        data = task.to_dict()
        for key in (
            "id",
            "title",
            "description",
            "status",
            "priority",
            "due_date",
            "assignee",
            "comment_count",
            "created_at",
        ):
            assert key in data


def test_comment_relationship(app):
    with app.app_context():
        task = db.session.get(Task, 1)
        assert task.to_dict()["comment_count"] >= 0
        for comment in task.comments:
            assert comment.author is not None
            assert "author" in comment.to_dict()


def test_delete_task_cascades_comments(app):
    with app.app_context():
        task = db.session.get(Task, 1)
        before = len(task.comments)
        if before == 0:
            from backend.models import Comment

            db.session.add(Comment(task_id=task.id, author_id=1, body="x"))
            db.session.commit()
            before = 1
        task_id = task.id
        db.session.delete(task)
        db.session.commit()
        from backend.models import Comment

        remaining = Comment.query.filter_by(task_id=task_id).count()
        assert remaining == 0, "comments should be deleted with the task"
