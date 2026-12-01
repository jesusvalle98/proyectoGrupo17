import os
from collections.abc import Mapping
from typing import Any

from flask import Flask
from werkzeug.exceptions import HTTPException

from app.blueprints.health import health_blueprint
from app.config import ENVIRONMENTS, parse_environment_bool


HTTP_ERROR_DETAILS = {
    400: ("BAD_REQUEST", "La solicitud no es válida."),
    401: ("UNAUTHENTICATED", "Se requiere autenticación."),
    403: ("FORBIDDEN", "No tienes permiso para realizar esta acción."),
    404: ("NOT_FOUND", "El recurso solicitado no existe."),
    409: ("CONFLICT", "La solicitud entra en conflicto con el estado actual."),
    422: ("VALIDATION_ERROR", "Los datos enviados no son válidos."),
    500: ("INTERNAL_ERROR", "Ocurrió un error interno."),
}


def create_app(config: Mapping[str, Any] | None = None) -> Flask:
    environment = os.environ.get("APP_ENV", "development").strip().lower()
    try:
        config_class = ENVIRONMENTS[environment]
    except KeyError as error:
        supported = ", ".join(sorted(ENVIRONMENTS))
        raise ValueError(f"APP_ENV debe ser uno de: {supported}.") from error

    app = Flask(__name__)
    app.config.from_object(config_class)
    if "SECRET_KEY" in os.environ:
        app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
    if "DATABASE_URL" in os.environ:
        app.config["DATABASE_URL"] = os.environ["DATABASE_URL"]
    if "SESSION_COOKIE_SECURE" in os.environ:
        app.config["SESSION_COOKIE_SECURE"] = parse_environment_bool(
            os.environ["SESSION_COOKIE_SECURE"]
        )
    if config is not None:
        app.config.from_mapping(config)

    if environment == "production" and not app.config.get("SECRET_KEY"):
        raise RuntimeError("SECRET_KEY es obligatoria en producción.")

    app.register_blueprint(health_blueprint)

    @app.errorhandler(HTTPException)
    def handle_http_error(error: HTTPException) -> tuple[dict[str, Any], int]:
        status_code = error.code or 500
        code, message = HTTP_ERROR_DETAILS.get(
            status_code,
            ("HTTP_ERROR", "La solicitud no pudo procesarse."),
        )
        return {"error": {"code": code, "message": message}}, status_code

    @app.errorhandler(Exception)
    def handle_unexpected_error(_: Exception) -> tuple[dict[str, Any], int]:
        app.logger.exception("Error interno al procesar una solicitud")
        return {
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "Ocurrió un error interno.",
            }
        }, 500

    return app
