# implementacion del primer endpoint de la ruta /entregas

from flask import (
    render_template,
    request,
    redirect,
    url_for,
    flash,
    current_app
)
from datetime import datetime
from decimal import Decimal, InvalidOperation
from sqlalchemy import text

from app.extensions import db
from app.modules.Entregas import bp

@bp.route("/", methods=["GET"])
def listar():

    sql = """
    SELECT q.nombre, t.nombre, e.responsable, e.peso_kg, e.estado 
    FROM `entrega` as e 
    INNER JOIN punto_acopio as q on q.id_punto = e.id_punto 
    INNER JOIN tipo_material AS t on t.id_tipo = e.id_tipo;
    """
    entregas = db.session.execute(
        text(sql)
    ).mappings().all()
    return render_template(
        "entregas/listar.html",
        entregas=entregas,
    )