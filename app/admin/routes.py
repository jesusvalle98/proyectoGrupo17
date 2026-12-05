from flask import abort, render_template
from flask_login import current_user, login_required

from app.admin import admin_bp


@admin_bp.get("/usuarios")
@login_required
def usuarios() -> str:
    if current_user.rol != "admin":
        abort(403)
    return render_template("admin/usuarios.html")
