from __future__ import annotations

from tests.conftest import ADMIN_EMAIL, TEST_PASSWORD
from tests.helpers import expired_token_for


def test_api_login_returns_jwt_and_public_user(client):
    response = client.post(
        "/api/v1/auth/login",
        json={"email": ADMIN_EMAIL, "password": TEST_PASSWORD},
    )
    assert response.status_code == 200
    assert response.json["token_type"] == "Bearer"
    assert response.json["expires_in"] == 900
    assert response.json["user"]["rol"] == "admin"
    assert "password_hash" not in response.json["user"]
    assert response.headers["Cache-Control"] == "no-store"

    token = response.json["access_token"]
    me_response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert me_response.status_code == 200
    assert me_response.json["user"]["email"] == ADMIN_EMAIL
    assert "password_hash" not in me_response.json["user"]


def test_api_authentication_rejects_invalid_and_expired_credentials(client, app):
    no_token = client.get("/api/v1/auth/me")
    assert no_token.status_code == 401
    assert no_token.json["error"]["code"] == "UNAUTHENTICATED"

    invalid_login = client.post(
        "/api/v1/auth/login",
        json={"email": ADMIN_EMAIL, "password": "wrong"},
    )
    assert invalid_login.status_code == 401
    assert invalid_login.json["error"]["message"] == "Correo o contraseña incorrectos"

    missing_fields = client.post("/api/v1/auth/login", json={"email": ADMIN_EMAIL})
    assert missing_fields.status_code == 422

    expired_token = expired_token_for(app, ADMIN_EMAIL)
    expired_response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {expired_token}"},
    )
    assert expired_response.status_code == 401
    assert expired_response.json["error"]["code"] == "UNAUTHENTICATED"
