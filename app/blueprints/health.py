from flask import Blueprint

health_blueprint = Blueprint("health", __name__)


@health_blueprint.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
