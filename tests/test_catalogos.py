from datetime import date
from decimal import Decimal

from app.extensions import db
from app.models import Entrega, PuntoAcopio, TipoMaterial, User
from tests.conftest import ADMIN_EMAIL, TEST_PASSWORD
from tests.helpers import csrf_from, login_web


def post_with_csrf(client, url, data=None):
    page = client.get(url)
    payload = dict(data or {})
    payload["csrf_token"] = csrf_from(page)
    return client.post(url, data=payload, follow_redirects=True)


def test_puntos_crud(client, app):
    login_web(client, ADMIN_EMAIL, TEST_PASSWORD)
    response = post_with_csrf(client, "/puntos/nuevo", {"nombre": "Acopio Centro", "direccion": "Av. Central 123"})
    assert response.status_code == 200
    assert b"Punto de acopio registrado" in response.data
    with app.app_context():
        punto = db.session.query(PuntoAcopio).filter_by(nombre="Acopio Centro").one()
        punto_id = punto.id_punto
    response = post_with_csrf(client, f"/puntos/{punto_id}/editar", {"nombre": "Acopio Norte", "direccion": "Zona Norte"})
    assert b"Punto actualizado" in response.data
    response = post_with_csrf(client, f"/puntos/{punto_id}/eliminar")
    assert b"Punto eliminado" in response.data


def test_material_crud(client, app):
    login_web(client, ADMIN_EMAIL, TEST_PASSWORD)
    response = post_with_csrf(client, "/materiales/nuevo", {"nombre": "Plástico PET"})
    assert b"Material registrado" in response.data
    with app.app_context():
        material = db.session.query(TipoMaterial).filter_by(nombre="Plástico PET").one()
        material_id = material.id_tipo
    response = post_with_csrf(client, f"/materiales/{material_id}/editar", {"nombre": "PET"})
    assert b"Material actualizado" in response.data
    response = post_with_csrf(client, f"/materiales/{material_id}/eliminar")
    assert b"Material eliminado" in response.data


def test_catalog_items_with_deliveries_cannot_be_deleted(client, app):
    login_web(client, ADMIN_EMAIL, TEST_PASSWORD)
    with app.app_context():
        punto = PuntoAcopio(nombre="Acopio ocupado", direccion="Calle 1")
        material = TipoMaterial(nombre="Cartón")
        db.session.add_all([punto, material])
        db.session.flush()
        admin = db.session.query(User).filter_by(email=ADMIN_EMAIL).one()
        db.session.add(Entrega(fecha=date.today(), responsable="Persona", peso_kg=Decimal("2.50"), estado="almacenado", id_punto=punto.id_punto, id_tipo=material.id_tipo, id_retiro=None, id_usuario=admin.id_usuario))
        db.session.commit()
        punto_id, material_id = punto.id_punto, material.id_tipo
    assert b"tiene entregas relacionadas" in post_with_csrf(client, f"/puntos/{punto_id}/eliminar").data
    assert b"tiene entregas relacionadas" in post_with_csrf(client, f"/materiales/{material_id}/eliminar").data


def test_operador_can_list_but_cannot_mutate_catalogs(client, app):
    from tests.conftest import OPERATOR_EMAIL

    login_web(client, OPERATOR_EMAIL, TEST_PASSWORD)
    assert client.get("/puntos/").status_code == 200
    assert client.get("/materiales/").status_code == 200
    assert client.get("/puntos/nuevo").status_code == 403
    assert client.get("/materiales/nuevo").status_code == 403
    with app.app_context():
        punto = PuntoAcopio(nombre="Solo lectura", direccion="Calle 2")
        material = TipoMaterial(nombre="Vidrio")
        db.session.add_all([punto, material])
        db.session.commit()
        punto_id, material_id = punto.id_punto, material.id_tipo
    puntos_page = client.get("/puntos/")
    materiales_page = client.get("/materiales/")
    puntos_token = csrf_from(puntos_page)
    materiales_token = csrf_from(materiales_page)
    assert client.post(
        f"/puntos/{punto_id}/eliminar", data={"csrf_token": puntos_token}
    ).status_code == 403
    assert client.post(
        f"/materiales/{material_id}/eliminar", data={"csrf_token": materiales_token}
    ).status_code == 403
