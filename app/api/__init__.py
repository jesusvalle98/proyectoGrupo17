from flask import Blueprint

api_bp = Blueprint("api", __name__, url_prefix="/api/v1")

from app.api import auth_routes as auth_routes  # noqa: E402,F401
from app.api import users_routes as users_routes  # noqa: E402,F401
