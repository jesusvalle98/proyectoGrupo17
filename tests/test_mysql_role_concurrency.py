from __future__ import annotations

import os
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4

import pytest
from sqlalchemy import create_engine, text

from app import create_app
from app.admin.service import LastAdministratorError, update_user_role
from app.extensions import db

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(
    not TEST_DATABASE_URL,
    reason="Set TEST_DATABASE_URL to an isolated MySQL/MariaDB database to run this check",
)


def test_concurrent_role_updates_cannot_remove_all_administrators():
    if not TEST_DATABASE_URL:
        pytest.skip("TEST_DATABASE_URL is not configured")

    engine = create_engine(TEST_DATABASE_URL)
    suffix = uuid4().hex
    email_a = f"role-test-a-{suffix}@example.test"
    email_b = f"role-test-b-{suffix}@example.test"
    original_roles: list[tuple[int, str]] = []
    user_ids: list[int] = []
    app = create_app(
        {
            "APP_ENV": "testing",
            "TESTING": True,
            "SECRET_KEY": "mysql-integration-session-test-key-0001",
            "JWT_SECRET_KEY": "mysql-integration-jwt-test-key-00000001",
            "SQLALCHEMY_DATABASE_URI": TEST_DATABASE_URL,
            "WTF_CSRF_ENABLED": False,
        }
    )

    try:
        with engine.begin() as connection:
            original_roles = [
                (row.id_usuario, row.rol)
                for row in connection.execute(text("SELECT id_usuario, rol FROM usuario"))
            ]
            connection.execute(text("UPDATE usuario SET rol = 'operador'"))
            for name, email in (("Role Test A", email_a), ("Role Test B", email_b)):
                result = connection.execute(
                    text(
                        "INSERT INTO usuario (nombre, email, password_hash, rol) "
                        "VALUES (:nombre, :email, :password_hash, 'admin')"
                    ),
                    {
                        "nombre": name,
                        "email": email,
                        "password_hash": "test-hash",
                    },
                )
                user_ids.append(int(result.lastrowid))

        barrier = Barrier(2)

        def demote_user(user_id: int) -> str:
            with app.app_context():
                barrier.wait(timeout=10)
                try:
                    update_user_role(user_id, "operador")
                except LastAdministratorError:
                    return "conflict"
                return "updated"

        with ThreadPoolExecutor(max_workers=2) as executor:
            outcomes = list(executor.map(demote_user, user_ids))

        assert sorted(outcomes) == ["conflict", "updated"]
        with engine.connect() as connection:
            remaining_admins = connection.scalar(
                text("SELECT COUNT(*) FROM usuario WHERE rol = 'admin'")
            )
        assert remaining_admins == 1
    finally:
        with engine.begin() as connection:
            connection.execute(
                text("DELETE FROM usuario WHERE email IN (:email_a, :email_b)"),
                {"email_a": email_a, "email_b": email_b},
            )
            for user_id, role in original_roles:
                connection.execute(
                    text("UPDATE usuario SET rol = :rol WHERE id_usuario = :user_id"),
                    {"rol": role, "user_id": user_id},
                )
        with app.app_context():
            db.session.remove()
        engine.dispose()
