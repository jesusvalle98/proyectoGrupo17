from __future__ import annotations

import pytest
from werkzeug.security import generate_password_hash

from app import create_app
from app.extensions import db
from app.models import User

ADMIN_EMAIL = "admin@example.com"
OPERATOR_EMAIL = "operator@example.com"
TEST_PASSWORD = "TestPassword2026!"


@pytest.fixture
def app():
    application = create_app(
        {
            "APP_ENV": "testing",
            "TESTING": True,
            "SECRET_KEY": "test-session-secret-key-0123456789",
            "JWT_SECRET_KEY": "test-jwt-secret-key-0123456789abc",
            "SQLALCHEMY_DATABASE_URI": "sqlite://",
            "WTF_CSRF_ENABLED": True,
            "SESSION_COOKIE_SECURE": False,
        }
    )
    with application.app_context():
        db.create_all()
        db.session.add_all(
            [
                User(
                    nombre="Test Administrator",
                    email=ADMIN_EMAIL,
                    password_hash=generate_password_hash(TEST_PASSWORD),
                    rol="admin",
                ),
                User(
                    nombre="Test Operator",
                    email=OPERATOR_EMAIL,
                    password_hash=generate_password_hash(TEST_PASSWORD),
                    rol="operador",
                ),
            ]
        )
        db.session.commit()
    yield application
    with application.app_context():
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()
