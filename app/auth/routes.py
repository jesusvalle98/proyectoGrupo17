from flask import Response, flash, redirect, render_template, url_for
from flask_login import current_user, login_user, logout_user

from app.auth import auth_bp
from app.auth.forms import LoginForm
from app.auth.service import authenticate_user


@auth_bp.get("/login")
def login() -> Response | str:
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    form = LoginForm()
    return render_template("auth/login.html", form=form)


@auth_bp.post("/login")
def login_submit() -> Response | str | tuple[str, int]:
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    form = LoginForm()
    if form.validate_on_submit():
        user = authenticate_user(form.email.data or "", form.password.data or "")
        if user is not None:
            login_user(user, remember=False, fresh=True)
            return redirect(url_for("main.dashboard"))
        flash("Correo o contraseña incorrectos", "danger")
    return render_template("auth/login.html", form=form), 200


@auth_bp.post("/logout")
def logout() -> Response:
    if current_user.is_authenticated:
        logout_user()
    return redirect(url_for("auth.login"))
