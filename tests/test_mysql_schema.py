from __future__ import annotations

import os

import pytest
from sqlalchemy import create_engine, inspect

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(
    not TEST_DATABASE_URL,
    reason="Set TEST_DATABASE_URL to an isolated MySQL/MariaDB database to run this check",
)


def test_mysql_user_table_matches_application_mapping():
    if not TEST_DATABASE_URL:
        pytest.skip("TEST_DATABASE_URL is not configured")

    engine = create_engine(TEST_DATABASE_URL)
    try:
        inspector = inspect(engine)
        assert "usuario" in inspector.get_table_names()
        columns = {column["name"] for column in inspector.get_columns("usuario")}
        assert columns == {
            "id_usuario",
            "nombre",
            "email",
            "password_hash",
            "rol",
        }
    finally:
        engine.dispose()
