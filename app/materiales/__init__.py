from flask import Blueprint

materiales_bp = Blueprint("materiales", __name__, url_prefix="/materiales")

from app.materiales import routes as routes  # noqa: E402,F401
