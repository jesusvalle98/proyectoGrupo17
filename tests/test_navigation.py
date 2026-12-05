from __future__ import annotations

from tests.conftest import ADMIN_EMAIL, OPERATOR_EMAIL, TEST_PASSWORD
from tests.helpers import login_web


def test_dashboard_shows_disabled_modules_and_admin_users_link(client):
    login_web(client, ADMIN_EMAIL, TEST_PASSWORD)
    response = client.get("/")
    assert response.status_code == 200
    assert b"Usuarios" in response.data
    assert b'aria-disabled="true"' in response.data
    assert b'href="/usuarios"' in response.data


def test_operator_does_not_see_users_and_cannot_open_user_page(client):
    login_web(client, OPERATOR_EMAIL, TEST_PASSWORD)
    dashboard = client.get("/")
    assert dashboard.status_code == 200
    assert b"Usuarios" not in dashboard.data

    users_page = client.get("/usuarios")
    assert users_page.status_code == 403
