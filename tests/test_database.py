from pathlib import Path

import pytest

import app.database as database
from app import create_app
from app.database import DatabaseSetupError, initialize_database


DATABASE_URL = "mysql+mysqlconnector://user:password@localhost:3306/reciclaje"
MARIADB_DATABASE_URL = (
    "mariadb+mariadbconnector://user:password@localhost:3306/reciclaje"
)


class FakeResult:
    def __init__(self, value):
        self.value = value

    def scalar_one_or_none(self):
        return self.value


class FakeConnection:
    def __init__(self, existing_database=None):
        self.existing_database = existing_database
        self.statements = []

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return None

    def exec_driver_sql(self, statement, parameters=None):
        if statement.startswith("SELECT SCHEMA_NAME"):
            return FakeResult(self.existing_database)
        self.statements.append(statement)
        return FakeResult(None)


class FakeEngine:
    def __init__(self, connection):
        self.connection = connection
        self.disposed = False

    def connect(self):
        return self.connection

    def dispose(self):
        self.disposed = True


@pytest.mark.parametrize("database_url", [DATABASE_URL, MARIADB_DATABASE_URL])
def test_initialize_runs_schema_and_seed_when_database_is_absent(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    database_url: str,
):
    connection = FakeConnection()
    engine = FakeEngine(connection)
    monkeypatch.setattr(database, "create_engine", lambda *_args, **_kwargs: engine)
    (tmp_path / "01_schema.sql").write_text(
        "DROP DATABASE IF EXISTS reciclaje; CREATE DATABASE reciclaje; "
        "USE reciclaje; CREATE TABLE example (id INT);",
        encoding="utf-8",
    )
    (tmp_path / "02_seed.sql").write_text(
        "USE reciclaje; INSERT INTO example VALUES (1);",
        encoding="utf-8",
    )

    initialize_database(database_url, sql_directory=tmp_path)

    assert any("CREATE DATABASE reciclaje" in sql for sql in connection.statements)
    assert not any("DROP DATABASE" in sql for sql in connection.statements)
    assert any("CREATE TABLE example" in sql for sql in connection.statements)
    assert any("INSERT INTO example" in sql for sql in connection.statements)
    assert engine.disposed is True


def test_existing_database_is_preserved_without_explicit_reset(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
):
    connection = FakeConnection(existing_database="reciclaje")
    engine = FakeEngine(connection)
    monkeypatch.setattr(database, "create_engine", lambda *_args, **_kwargs: engine)
    (tmp_path / "01_schema.sql").write_text(
        "DROP DATABASE reciclaje;", encoding="utf-8"
    )
    (tmp_path / "02_seed.sql").write_text(
        "INSERT INTO example VALUES (1);", encoding="utf-8"
    )

    with pytest.raises(DatabaseSetupError, match="--reset"):
        initialize_database(DATABASE_URL, sql_directory=tmp_path)

    assert connection.statements == []
    assert engine.disposed is True


def test_reset_option_executes_destructive_schema(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
):
    connection = FakeConnection(existing_database="reciclaje")
    engine = FakeEngine(connection)
    monkeypatch.setattr(database, "create_engine", lambda *_args, **_kwargs: engine)
    (tmp_path / "01_schema.sql").write_text(
        "DROP DATABASE reciclaje;", encoding="utf-8"
    )
    (tmp_path / "02_seed.sql").write_text(
        "INSERT INTO example VALUES (1);", encoding="utf-8"
    )

    initialize_database(DATABASE_URL, reset=True, sql_directory=tmp_path)

    assert connection.statements == [
        "DROP DATABASE reciclaje",
        "INSERT INTO example VALUES (1)",
    ]


def test_project_sql_files_are_applied_without_default_database_drop(
    monkeypatch: pytest.MonkeyPatch,
):
    connection = FakeConnection()
    engine = FakeEngine(connection)
    monkeypatch.setattr(database, "create_engine", lambda *_args, **_kwargs: engine)

    initialize_database(DATABASE_URL)

    assert not any("DROP DATABASE" in sql for sql in connection.statements)
    assert any("CREATE DATABASE reciclaje" in sql for sql in connection.statements)
    assert any("CREATE TABLE punto_acopio" in sql for sql in connection.statements)
    assert any("INSERT INTO usuario" in sql for sql in connection.statements)


def test_missing_database_url_returns_controlled_error():
    with pytest.raises(DatabaseSetupError, match="DATABASE_URL"):
        initialize_database(None)


def test_database_url_is_loaded_from_environment(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("DATABASE_URL", DATABASE_URL)

    app = create_app()

    assert app.config["DATABASE_URL"] == DATABASE_URL


def test_database_url_rejects_other_database_name():
    with pytest.raises(DatabaseSetupError, match="reciclaje"):
        initialize_database("mysql+mysqlconnector://user:password@localhost:3306/other")


def test_database_url_rejects_unsupported_driver():
    with pytest.raises(DatabaseSetupError, match="mariadb\\+mariadbconnector"):
        initialize_database("postgresql://user:password@localhost/reciclaje")


def test_connection_error_returns_controlled_message(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
):
    class FailedEngine:
        def connect(self):
            raise database.SQLAlchemyError("sensitive connection detail")

        def dispose(self):
            pass

    monkeypatch.setattr(
        database, "create_engine", lambda *_args, **_kwargs: FailedEngine()
    )
    (tmp_path / "01_schema.sql").write_text(
        "CREATE DATABASE reciclaje;", encoding="utf-8"
    )
    (tmp_path / "02_seed.sql").write_text("USE reciclaje;", encoding="utf-8")

    with pytest.raises(DatabaseSetupError, match="No se pudo conectar") as error:
        initialize_database(DATABASE_URL, sql_directory=tmp_path)

    assert "sensitive connection detail" not in str(error.value)
