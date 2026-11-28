"""Shared pytest fixtures.

Authored by: 刘偌晗 (QA owner)
"""

import pytest

from backend.app import create_app


@pytest.fixture()
def app():
    """A Flask app bound to an in-memory SQLite database."""
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        }
    )
    yield app


@pytest.fixture()
def client(app):
    """A Flask test client."""
    return app.test_client()
