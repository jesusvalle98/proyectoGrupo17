import re
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, make_url
from sqlalchemy.exc import SQLAlchemyError


DATABASE_NAME = "reciclaje"
SQL_DIRECTORY = Path(__file__).resolve().parent.parent / "bd"
SUPPORTED_DRIVERS = {
    "mysql+mysqlconnector",
    "mariadb+mariadbconnector",
}


class DatabaseSetupError(RuntimeError):
    pass


def _read_sql_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except OSError as error:
        raise DatabaseSetupError(
            f"No se pudo leer el script SQL: {path.name}."
        ) from error


def _split_statements(script: str) -> list[str]:
    return [statement.strip() for statement in script.split(";") if statement.strip()]


def _schema_statements(script: str, *, reset: bool) -> list[str]:
    statements = []
    for statement in _split_statements(script):
        uncommented = re.sub(r"(?m)^\s*--.*$", "", statement).strip()
        if not reset and uncommented.upper().startswith("DROP DATABASE"):
            continue
        statements.append(statement)
    return statements


def initialize_database(
    database_url: str | None,
    *,
    reset: bool = False,
    sql_directory: Path = SQL_DIRECTORY,
) -> None:
    if not database_url:
        raise DatabaseSetupError(
            "DATABASE_URL es obligatoria para inicializar la base de datos."
        )

    try:
        database_url_config = make_url(database_url)
    except SQLAlchemyError as error:
        raise DatabaseSetupError("DATABASE_URL no tiene un formato válido.") from error

    if database_url_config.drivername not in SUPPORTED_DRIVERS:
        raise DatabaseSetupError(
            "DATABASE_URL debe usar mysql+mysqlconnector o mariadb+mariadbconnector."
        )
    if database_url_config.database != DATABASE_NAME:
        raise DatabaseSetupError(
            f"DATABASE_URL debe apuntar a la base {DATABASE_NAME}."
        )

    schema_sql = _read_sql_file(sql_directory / "01_schema.sql")
    seed_sql = _read_sql_file(sql_directory / "02_seed.sql")
    server_url = database_url_config.set(database=None)
    engine: Engine | None = None

    try:
        engine = create_engine(server_url, pool_pre_ping=True)
        with engine.connect() as connection:
            existing_database = connection.exec_driver_sql(
                "SELECT SCHEMA_NAME FROM INFORMATION_SCHEMA.SCHEMATA "
                "WHERE SCHEMA_NAME = %s",
                (DATABASE_NAME,),
            ).scalar_one_or_none()

            if existing_database and not reset:
                raise DatabaseSetupError(
                    f"La base {DATABASE_NAME} ya existe. "
                    "Para borrarla y recrearla, vuelva a ejecutar con --reset."
                )

            for statement in _schema_statements(schema_sql, reset=reset):
                connection.exec_driver_sql(statement)
            for statement in _split_statements(seed_sql):
                connection.exec_driver_sql(statement)
    except DatabaseSetupError:
        raise
    except SQLAlchemyError as error:
        raise DatabaseSetupError(
            "No se pudo conectar o inicializar la base de datos. "
            "Verifique DATABASE_URL, el servidor y los permisos de la cuenta."
        ) from error
    finally:
        if engine is not None:
            engine.dispose()
