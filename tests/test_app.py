import pytest
from flask import Flask
from werkzeug.exceptions import InternalServerError

from app import create_app


@pytest.fixture
def app(monkeypatch: pytest.MonkeyPatch) -> Flask:
    monkeypatch.setenv("APP_ENV", "test")
    return create_app()


def test_health_check_returns_ok(app):
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_not_found_uses_central_error_format(app):
    response = app.test_client().get("/not-found")

    assert response.status_code == 404
    assert response.get_json() == {
        "error": {
            "code": "NOT_FOUND",
            "message": "El recurso solicitado no existe.",
        }
    }


def test_unexpected_error_does_not_expose_exception_details(app):
    app.config["PROPAGATE_EXCEPTIONS"] = False

    @app.get("/failure")
    def failure():
        raise RuntimeError("internal detail")

    response = app.test_client().get("/failure")

    assert response.status_code == 500
    assert response.get_json() == {
        "error": {
            "code": "INTERNAL_ERROR",
            "message": "Ocurrió un error interno.",
        }
    }
    assert "internal detail" not in response.get_data(as_text=True)


def test_http_500_uses_internal_error_code(app):
    app.config["PROPAGATE_EXCEPTIONS"] = False

    @app.get("/http-failure")
    def http_failure():
        raise InternalServerError()

    response = app.test_client().get("/http-failure")

    assert response.status_code == 500
    assert response.get_json()["error"]["code"] == "INTERNAL_ERROR"


def test_production_requires_secret_key(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.delenv("SECRET_KEY", raising=False)

    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app()


def test_production_config_reads_environment(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("SECRET_KEY", "production-secret")
    monkeypatch.setenv("SESSION_COOKIE_SECURE", "true")

    app = create_app()

    assert app.config["SECRET_KEY"] == "production-secret"
    assert app.config["SESSION_COOKIE_SECURE"] is True


def test_session_cookie_secure_environment_is_parsed(
    monkeypatch: pytest.MonkeyPatch,
):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("SECRET_KEY", "production-secret")
    monkeypatch.setenv("SESSION_COOKIE_SECURE", "false")

    app = create_app()

    assert app.config["SESSION_COOKIE_SECURE"] is False


def test_development_environment_enables_debug(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "development")

    app = create_app()

    assert app.debug is True


def test_app_config_can_be_overridden(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "test")

    app = create_app({"SECRET_KEY": "custom-test-secret", "DEBUG": True})

    assert app.config["TESTING"] is True
    assert app.config["SECRET_KEY"] == "custom-test-secret"
    assert app.config["DEBUG"] is True


def test_unknown_environment_is_rejected(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "staging")

    with pytest.raises(ValueError, match="APP_ENV"):
        create_app()
