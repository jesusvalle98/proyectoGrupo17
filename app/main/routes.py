from flask import render_template
from flask_login import current_user, login_required

from app.main import main_bp


@main_bp.get("/")
@login_required
def dashboard() -> str:
    return render_template("main/dashboard.html", user=current_user)
