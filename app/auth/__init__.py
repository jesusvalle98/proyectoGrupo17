from flask import Blueprint

auth_bp = Blueprint("auth", __name__)

from app.auth import routes as routes  # noqa: E402,F401
