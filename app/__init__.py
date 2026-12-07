from __future__ import annotations

from typing import Any

from flask import Flask, Response, jsonify, redirect, request, url_for
from flask_login import current_user
from flask_wtf.csrf import CSRFError
from werkzeug.exceptions import HTTPException

from app.admin import admin_bp
from app.api import api_bp
from app.auth import auth_bp
from app.config import Config
from app.extensions import csrf, db, jwt, login_manager
from app.main import main_bp
from app.puntos import puntos_bp
from app.materiales import materiales_bp
from app.models import User
#from app.modules import Entregas
from app.security.tokens import create_user_token

#importacion de blueprint para entregas
from app.modules.Entregas import bp as entregas_bp


def create_app(config: dict[str, Any] | None = None) -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)
    if config:
        app.config.from_mapping(config)
    _validate_configuration(app)

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    jwt.init_app(app)
    csrf.exempt(api_bp)

    login_manager.login_view = "auth.login"
    login_manager.login_message = None

    @login_manager.user_loader
    def load_user(user_id: str) -> User | None:
        try:
            parsed_user_id = int(user_id)
        except (TypeError, ValueError):
            return None
        return db.session.get(User, parsed_user_id)

    @login_manager.unauthorized_handler
    def unauthorized() -> Any:
        if request.path.startswith("/api/"):
            return _json_error("UNAUTHENTICATED", "Autenticación requerida", 401)
        return redirect(url_for("auth.login"))

    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(puntos_bp)
    app.register_blueprint(materiales_bp)

    #creacion de blueprint para entregas
    app.register_blueprint(entregas_bp, url_prefix="/entregas")

    @app.context_processor
    def inject_shared_template_values() -> dict[str, Any]:
        from app.main.navigation import build_navigation

        token = create_user_token(current_user) if current_user.is_authenticated else ""
        return {
            "api_access_token": token,
            "navigation_items": (
                build_navigation(current_user.rol) if current_user.is_authenticated else []
            ),
        }

    @app.after_request
    def prevent_private_response_caching(response: Any) -> Any:
        if current_user.is_authenticated or request.path.startswith("/api/v1/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    @app.errorhandler(CSRFError)
    def handle_csrf_error(error: CSRFError) -> Any:
        if request.path.startswith("/api/"):
            return _json_error("BAD_REQUEST", "Solicitud CSRF inválida", 400)
        return error.get_response()

    @app.errorhandler(HTTPException)
    def handle_http_error(error: HTTPException) -> Any:
        if request.path.startswith("/api/"):
            code = {
                400: "BAD_REQUEST",
                401: "UNAUTHENTICATED",
                403: "FORBIDDEN",
                404: "NOT_FOUND",
                405: "METHOD_NOT_ALLOWED",
                409: "CONFLICT",
                413: "PAYLOAD_TOO_LARGE",
                422: "VALIDATION_ERROR",
            }.get(error.code or 500, "INTERNAL_ERROR")
            return _json_error(code, _public_http_message(error.code), error.code or 500)
        return error.get_response()

    @jwt.unauthorized_loader
    def missing_jwt(_reason: str) -> Any:
        return _json_error("UNAUTHENTICATED", "Autenticación requerida", 401)

    @jwt.invalid_token_loader
    def invalid_jwt(_reason: str) -> Any:
        return _json_error("UNAUTHENTICATED", "Token inválido", 401)

    @jwt.expired_token_loader
    def expired_jwt(_jwt_header: dict[str, Any], _jwt_payload: dict[str, Any]) -> Any:
        return _json_error("UNAUTHENTICATED", "Token expirado", 401)

    return app


def _validate_configuration(app: Flask) -> None:
    if app.config.get("TESTING"):
        return
    required_keys = {
        "APP_ENV": app.config.get("APP_ENV"),
        "SECRET_KEY": app.config.get("SECRET_KEY"),
        "JWT_SECRET_KEY": app.config.get("JWT_SECRET_KEY"),
        "DATABASE_URL": app.config.get("SQLALCHEMY_DATABASE_URI"),
    }
    missing = [
        key
        for key, value in required_keys.items()
        if not isinstance(value, str) or not value.strip()
    ]
    if missing:
        raise RuntimeError("Faltan variables de configuración obligatorias: " + ", ".join(missing))

    if app.config["APP_ENV"] not in {"development", "testing", "production"}:
        raise RuntimeError("APP_ENV debe ser development, testing o production")

    secret_key = app.config["SECRET_KEY"]
    jwt_secret_key = app.config["JWT_SECRET_KEY"]
    if len(secret_key.encode("utf-8")) < 32 or len(jwt_secret_key.encode("utf-8")) < 32:
        raise RuntimeError("SECRET_KEY y JWT_SECRET_KEY deben tener al menos 32 bytes")
    if secret_key == jwt_secret_key:
        raise RuntimeError("SECRET_KEY y JWT_SECRET_KEY deben ser distintas")

    if not app.config["SQLALCHEMY_DATABASE_URI"].startswith("mysql+pymysql://"):
        raise RuntimeError("DATABASE_URL debe usar el esquema mysql+pymysql")

    if app.config["APP_ENV"] == "production" and not app.config["SESSION_COOKIE_SECURE"]:
        raise RuntimeError("SESSION_COOKIE_SECURE debe estar activado en producción")


def _json_error(code: str, message: str, status: int) -> tuple[Response, int]:
    return jsonify(error={"code": code, "message": message}), status


def _public_http_message(status: int | None) -> str:
    return {
        400: "Solicitud JSON inválida",
        401: "Autenticación requerida",
        403: "Permiso insuficiente",
        404: "Recurso no encontrado",
        405: "Método no permitido",
        409: "Conflicto con el estado actual",
        413: "La solicitud supera el tamaño máximo permitido",
        422: "Los datos enviados no son válidos",
    }.get(status, "Error interno")
