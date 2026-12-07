from flask import Blueprint

puntos_bp = Blueprint("puntos", __name__, url_prefix="/puntos")

from app.puntos import routes as routes  # noqa: E402,F401
