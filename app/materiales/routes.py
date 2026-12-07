from flask import abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.materiales import materiales_bp
from app.materiales.service import (MaterialDuplicadoError, MaterialEnUsoError,
                                    eliminar_material, guardar_material,
                                    listar_materiales, obtener_material)
from app.models import TipoMaterial


def _require_admin() -> None:
    if current_user.rol != "admin":
        abort(403)


@materiales_bp.get("/")
@login_required
def listar():
    return render_template("materiales/listar.html", materiales=listar_materiales())


@materiales_bp.route("/nuevo", methods=["GET", "POST"])
@login_required
def nuevo():
    _require_admin()
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        if not nombre:
            flash("El nombre del material es obligatorio.", "warning")
        elif len(nombre) > 50:
            flash("El nombre no puede superar los 50 caracteres.", "warning")
        else:
            try:
                guardar_material(TipoMaterial(), nombre)
            except MaterialDuplicadoError:
                flash("Ya existe un material con ese nombre.", "danger")
            else:
                flash("Material registrado correctamente.", "success")
                return redirect(url_for("materiales.listar"))
    return render_template("materiales/formulario.html", material=None)


@materiales_bp.route("/<int:id_tipo>/editar", methods=["GET", "POST"])
@login_required
def editar(id_tipo: int):
    _require_admin()
    material = obtener_material(id_tipo)
    if material is None:
        abort(404)
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        if not nombre:
            flash("El nombre del material es obligatorio.", "warning")
        elif len(nombre) > 50:
            flash("El nombre no puede superar los 50 caracteres.", "warning")
        else:
            try:
                guardar_material(material, nombre)
            except MaterialDuplicadoError:
                flash("Ya existe otro material con ese nombre.", "danger")
            else:
                flash("Material actualizado correctamente.", "success")
                return redirect(url_for("materiales.listar"))
    return render_template("materiales/formulario.html", material=material)


@materiales_bp.post("/<int:id_tipo>/eliminar")
@login_required
def eliminar(id_tipo: int):
    _require_admin()
    material = obtener_material(id_tipo)
    if material is None:
        abort(404)
    try:
        eliminar_material(material)
    except MaterialEnUsoError:
        flash("No se puede eliminar: el material tiene entregas relacionadas.", "warning")
    else:
        flash("Material eliminado correctamente.", "success")
    return redirect(url_for("materiales.listar"))
