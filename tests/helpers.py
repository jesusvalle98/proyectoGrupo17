from __future__ import annotations

import re
from datetime import timedelta

from flask import Flask
from flask.testing import FlaskClient
from flask_jwt_extended import create_access_token

from app.extensions import db
from app.models import User

CSRF_PATTERN = re.compile(
    r'<input[^>]*name="csrf_token"[^>]*value="([^"]+)"',
)


def csrf_from(response) -> str:
    match = CSRF_PATTERN.search(response.get_data(as_text=True))
    if match is None:
        raise AssertionError("Response did not contain a CSRF token")
    return match.group(1)


def login_web(client: FlaskClient, email: str, password: str) -> None:
    response = client.get("/login")
    csrf_token = csrf_from(response)
    response = client.post(
        "/login",
        data={"email": email, "password": password, "csrf_token": csrf_token},
    )
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/")


def token_for(app: Flask, email: str) -> str:
    with app.app_context():
        user = db.session.scalar(db.select(User).where(User.email == email))
        assert user is not None
        return create_access_token(identity=str(user.id_usuario))


def expired_token_for(app: Flask, email: str) -> str:
    with app.app_context():
        user = db.session.scalar(db.select(User).where(User.email == email))
        assert user is not None
        return create_access_token(
            identity=str(user.id_usuario),
            expires_delta=timedelta(seconds=-1),
        )
