from __future__ import annotations

from tests.conftest import ADMIN_EMAIL, OPERATOR_EMAIL
from tests.helpers import token_for


def bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_only_admin_can_list_users_and_response_omits_password_hash(client, app):
    admin_response = client.get(
        "/api/v1/usuarios",
        headers=bearer(token_for(app, ADMIN_EMAIL)),
    )
    assert admin_response.status_code == 200
    assert len(admin_response.json["items"]) == 2
    assert "password_hash" not in admin_response.json["items"][0]

    operator_response = client.get(
        "/api/v1/usuarios",
        headers=bearer(token_for(app, OPERATOR_EMAIL)),
    )
    assert operator_response.status_code == 403
    assert operator_response.json["error"]["code"] == "FORBIDDEN"


def test_admin_can_change_user_role(client, app):
    operator_id = next(
        item["id"]
        for item in client.get(
            "/api/v1/usuarios",
            headers=bearer(token_for(app, ADMIN_EMAIL)),
        ).json["items"]
        if item["email"] == OPERATOR_EMAIL
    )
    response = client.put(
        f"/api/v1/usuarios/{operator_id}",
        json={"rol": "admin"},
        headers=bearer(token_for(app, ADMIN_EMAIL)),
    )
    assert response.status_code == 200
    assert response.json["user"]["rol"] == "admin"


def test_operator_cannot_change_user_role(client, app):
    response = client.put(
        "/api/v1/usuarios/1",
        json={"rol": "operador"},
        headers=bearer(token_for(app, OPERATOR_EMAIL)),
    )
    assert response.status_code == 403


def test_last_admin_cannot_be_demoted(client, app):
    admin_token = token_for(app, ADMIN_EMAIL)
    demote_last_admin = client.put(
        "/api/v1/usuarios/1",
        json={"rol": "operador"},
        headers=bearer(admin_token),
    )
    assert demote_last_admin.status_code == 409
    assert demote_last_admin.json["error"]["code"] == "CONFLICT"
    users = client.get("/api/v1/usuarios", headers=bearer(admin_token)).json["items"]
    admin = next(user for user in users if user["email"] == ADMIN_EMAIL)
    assert admin["rol"] == "admin"


def test_user_role_update_rejects_invalid_payload(client, app):
    token = token_for(app, ADMIN_EMAIL)
    invalid_role = client.put(
        "/api/v1/usuarios/2",
        json={"rol": "manager"},
        headers=bearer(token),
    )
    extra_field = client.put(
        "/api/v1/usuarios/2",
        json={"rol": "operador", "email": "changed@example.com"},
        headers=bearer(token),
    )
    assert invalid_role.status_code == 422
    assert extra_field.status_code == 422


def test_all_api_routes_require_jwt(client):
    response = client.put(
        "/api/v1/usuarios/2",
        json={"rol": "admin"},
    )
    assert response.status_code == 401
