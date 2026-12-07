#Implementacion de endpoints

from dbm import error
from copy import error
from flask import (
    render_template,
    request,
    redirect,
    url_for,
    abort,
    flash,
    current_app
)
from datetime import datetime
from decimal import Decimal, InvalidOperation
from sqlalchemy import text
from app.extensions import db
from app.modules.Entregas import bp
from flask_login import login_required, current_user

# implementacion del primer endpoint de la ruta /entregas (finalmente con busqueda y filtro)

@bp.route("/", methods=["GET"])
def listar():
    puntos = db.session.execute(
        text("""SELECT id_punto, nombre FROM punto_acopio ORDER BY nombre""")
    ).mappings().all()

    materiales = db.session.execute(
        text("""SELECT id_tipo, nombre FROM tipo_material ORDER BY nombre""")
    ).mappings().all()

    #busquedas
    q = request.args.get("q", "").strip()
    id_punto = request.args.get("id_punto", type=int)
    id_tipo = request.args.get("id_tipo", type=int)
    desde = request.args.get("desde", "")
    hasta = request.args.get("hasta", "")

    condiciones = []
    parametros = {}

    if q:
        condiciones.append("""(e.responsable LIKE :q OR p.nombre LIKE :q OR t.nombre LIKE :q)"""
        )
        parametros["q"] = f"%{q}%"

    if id_punto:
        condiciones.append("e.id_punto = :punto")
        parametros["punto"] = id_punto

    if id_tipo:
        condiciones.append("e.id_tipo = :tipo")
        parametros["tipo"] = id_tipo

    if desde:
        condiciones.append("e.fecha >= :desde")
        parametros["desde"] = desde

    if hasta:
        condiciones.append("e.fecha <= :hasta")
        parametros ["hasta"] = hasta

    #Consulta principal con filtros
    sql = """SELECT e.*, p.nombre AS punto_nombre, t.nombre AS tipo_nombre FROM entrega e INNER JOIN punto_acopio p ON p.id_punto = e.id_punto INNER JOIN tipo_material t ON t.id_tipo = e.id_tipo"""

    if condiciones:
        sql += " WHERE " + " AND ".join(condiciones)
    sql += " ORDER BY e.fecha DESC"

    entregas = db.session.execute(
        text(sql),
        parametros
    ).mappings().all()

    return render_template(
        "entregas/listar.html",
        entregas=entregas,
        puntos=puntos,
        materiales=materiales,
        filtros={
            "q": q,
            "id_punto": id_punto,
            "id_tipo": id_tipo,
            "desde": desde,
            "hasta": hasta
        }
    )

'''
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
'''
#Implementacion del segundo endpoint de la ruta /entregas/registrar

@bp.route("/registrar", methods=["GET", "POST"])
@login_required
def registrar():
    if current_user.rol != "admin":
        abort(403)

    # 1. Obtener puntos de acopio
    puntos = db.session.execute(
        text("""
            SELECT id_punto, nombre
            FROM punto_acopio
            ORDER BY nombre
        """)
    ).mappings().all()

    # 2. Obtener tipos de material
    materiales = db.session.execute(
        text("""
            SELECT id_tipo, nombre
            FROM tipo_material
            ORDER BY nombre
        """)
    ).mappings().all()

    # 3. Procesar el formulario
    if request.method == "POST":

        id_punto = request.form.get("id_punto", type=int)
        id_tipo = request.form.get("id_tipo", type=int)
        responsable = request.form.get("responsable", "").strip()
        fecha_texto = request.form.get("fecha", "")
        peso_texto = request.form.get("peso_kg", "")

        try:
            # Validar selecciones
            if not id_punto or not id_tipo:
                raise ValueError("Selecciona un punto y un material.")

            if not responsable:
                raise ValueError("El responsable es obligatorio.")

            if len(responsable) > 100:
                raise ValueError("El responsable no puede superar 100 caracteres.")

            # Convertir fecha
            fecha = datetime.strptime(
                fecha_texto, "%Y-%m-%d"
            ).date()

            # Convertir peso
            peso = Decimal(peso_texto)

            if not peso.is_finite() or peso <= 0:
                raise ValueError("El peso debe ser mayor que cero.")

            if peso > Decimal("99999999.99"):
                raise ValueError("El peso supera el límite permitido.")

            # 4. Comprobar que el punto exista
            punto = db.session.execute(
                text("""
                    SELECT id_punto
                    FROM punto_acopio
                    WHERE id_punto = :id
                """),
                {"id": id_punto}
            ).first()

            # 5. Comprobar que el material exista
            material = db.session.execute(
                text("""
                    SELECT id_tipo
                    FROM tipo_material
                    WHERE id_tipo = :id
                """),
                {"id": id_tipo}
            ).first()

            if not punto or not material:
                raise ValueError("El punto o material seleccionado no existe.")

            # 6. Obtener el usuario que inició sesión
            id_usuario = int(current_user.get_id())

            # 7. Insertar la entrega en MySQL
            db.session.execute(
                text("""
                    INSERT INTO entrega (
                        fecha,
                        responsable,
                        peso_kg,
                        id_punto,
                        id_tipo,
                        id_usuario
                    )
                    VALUES (
                        :fecha,
                        :responsable,
                        :peso,
                        :id_punto,
                        :id_tipo,
                        :id_usuario
                    )
                """),
                {
                    "fecha": fecha,
                    "responsable": responsable,
                    "peso": peso,
                    "id_punto": id_punto,
                    "id_tipo": id_tipo,
                    "id_usuario": id_usuario
                }
            )

            # 8. Confirmar los cambios
            db.session.commit()

            flash("Entrega registrada correctamente.", "success")

            return redirect(url_for("entregas.listar"))

        except (ValueError, InvalidOperation) as error:
            db.session.rollback()
            flash(str(error), "danger")

        except Exception:
            db.session.rollback()

            current_app.logger.exception(
                "Error al registrar la entrega"
            )

            flash("Ocurrió un error al registrar la entrega.", "danger")

    return render_template(
        "entregas/registrar.html",
        puntos=puntos,
        materiales=materiales
    )