from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.puntos import puntos_bp
from app.puntos.service import (PuntoDuplicadoError, PuntoEnUsoError, eliminar_punto,
                                guardar_punto, listar_puntos, obtener_punto)
from app.models import PuntoAcopio


def _require_admin() -> None:
    if current_user.rol != "admin":
        abort(403)


@puntos_bp.get("/")
@login_required
def listar():
    return render_template("puntos/listar.html", puntos=listar_puntos())


@puntos_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def nuevo():
    _require_admin()
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        direccion = request.form.get("direccion", "").strip()
        if not nombre or not direccion:
            flash("Completa el nombre y la dirección.", "warning")
        elif len(nombre) > 100 or len(direccion) > 200:
            flash("El nombre o la dirección superan la longitud permitida.", "warning")
        else:
            try:
                guardar_punto(PuntoAcopio(), nombre, direccion)
            except PuntoDuplicadoError:
                flash("Ya existe un punto de acopio con ese nombre.", "danger")
            else:
                flash("Punto de acopio registrado correctamente.", "success")
                return redirect(url_for("puntos.listar"))
    return render_template("puntos/formulario.html", punto=None)


@puntos_bp.route("/<int:id_punto>/editar", methods=["GET", "POST"])
@login_required
def editar(id_punto: int):
    _require_admin()
    punto = obtener_punto(id_punto)
    if punto is None:
        abort(404)
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        direccion = request.form.get("direccion", "").strip()
        if not nombre or not direccion:
            flash("Completa el nombre y la dirección.", "warning")
        elif len(nombre) > 100 or len(direccion) > 200:
            flash("El nombre o la dirección superan la longitud permitida.", "warning")
        else:
            try:
                guardar_punto(punto, nombre, direccion)
            except PuntoDuplicadoError:
                flash("Ya existe otro punto con ese nombre.", "danger")
            else:
                flash("Punto actualizado correctamente.", "success")
                return redirect(url_for("puntos.listar"))
    return render_template("puntos/formulario.html", punto=punto)


@puntos_bp.post("/<int:id_punto>/eliminar")
@login_required
def eliminar(id_punto: int):
    _require_admin()
    punto = obtener_punto(id_punto)
    if punto is None:
        abort(404)
    try:
        eliminar_punto(punto)
    except PuntoEnUsoError:
        flash("No se puede eliminar: el punto tiene entregas relacionadas.", "warning")
    else:
        flash("Punto eliminado correctamente.", "success")
    return redirect(url_for("puntos.listar"))
