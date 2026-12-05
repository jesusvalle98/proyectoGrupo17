from __future__ import annotations

import pytest

from app import create_app
from tests.conftest import ADMIN_EMAIL, TEST_PASSWORD
from tests.helpers import csrf_from, login_web


def test_login_creates_session_and_logout_clears_it(client):
    login_web(client, ADMIN_EMAIL, TEST_PASSWORD)

    dashboard = client.get("/")
    assert dashboard.status_code == 200
    assert b"Hola, Test Administrator" in dashboard.data
    assert dashboard.headers["Cache-Control"] == "no-store"
    csrf_token = csrf_from(dashboard)

    logout_response = client.post("/logout", data={"csrf_token": csrf_token})
    assert logout_response.status_code == 302
    assert logout_response.headers["Location"].endswith("/login")

    dashboard_response = client.get("/", follow_redirects=False)
    assert dashboard_response.status_code == 302
    assert dashboard_response.headers["Location"].endswith("/login")


def test_login_uses_same_message_for_unknown_email_and_bad_password(client):
    page = client.get("/login")
    csrf_token = csrf_from(page)

    unknown_email = client.post(
        "/login",
        data={
            "email": "unknown@example.com",
            "password": TEST_PASSWORD,
            "csrf_token": csrf_token,
        },
    )
    wrong_password = client.post(
        "/login",
        data={
            "email": ADMIN_EMAIL,
            "password": "wrong",
            "csrf_token": csrf_token,
        },
    )
    assert unknown_email.status_code == wrong_password.status_code == 200
    assert b"Correo o contrase\xc3\xb1a incorrectos" in unknown_email.data
    assert b"Correo o contrase\xc3\xb1a incorrectos" in wrong_password.data


def test_login_rejects_missing_csrf_token(client):
    response = client.post(
        "/login",
        data={"email": ADMIN_EMAIL, "password": TEST_PASSWORD},
    )
    assert response.status_code == 400


def test_private_html_routes_redirect_anonymous_visitors(client):
    response = client.get("/")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_app_factory_rejects_missing_runtime_configuration():
    try:
        create_app(
            {
                "APP_ENV": None,
                "SECRET_KEY": None,
                "JWT_SECRET_KEY": None,
                "SQLALCHEMY_DATABASE_URI": None,
            }
        )
    except RuntimeError as error:
        assert "APP_ENV" in str(error)
        assert "DATABASE_URL" in str(error)
    else:
        raise AssertionError("Missing runtime configuration should fail")


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"APP_ENV": "staging"}, "APP_ENV"),
        ({"SECRET_KEY": "short"}, "32 bytes"),
        ({"JWT_SECRET_KEY": "test-session-secret-key-0123456789"}, "distintas"),
        ({"SQLALCHEMY_DATABASE_URI": "sqlite://"}, "DATABASE_URL"),
        (
            {"APP_ENV": "production", "SESSION_COOKIE_SECURE": False},
            "SESSION_COOKIE_SECURE",
        ),
    ],
)
def test_app_factory_rejects_invalid_runtime_configuration(overrides, message):
    configuration = {
        "APP_ENV": "development",
        "SECRET_KEY": "test-session-secret-key-0123456789",
        "JWT_SECRET_KEY": "test-jwt-secret-key-0123456789abc",
        "SQLALCHEMY_DATABASE_URI": "mysql+pymysql://user:pass@localhost/db",
    }

    with pytest.raises(RuntimeError, match=message):
        create_app(configuration | overrides)
