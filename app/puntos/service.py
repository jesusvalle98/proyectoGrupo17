from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import Entrega, PuntoAcopio


class PuntoEnUsoError(Exception):
    pass


class PuntoDuplicadoError(Exception):
    pass


def listar_puntos() -> list[PuntoAcopio]:
    return list(db.session.scalars(select(PuntoAcopio).order_by(PuntoAcopio.nombre)).all())


def obtener_punto(id_punto: int) -> PuntoAcopio | None:
    return db.session.get(PuntoAcopio, id_punto)


def guardar_punto(punto: PuntoAcopio, nombre: str, direccion: str) -> None:
    punto.nombre, punto.direccion = nombre, direccion
    db.session.add(punto)
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise PuntoDuplicadoError from exc


def eliminar_punto(punto: PuntoAcopio) -> None:
    if db.session.scalar(select(Entrega.id_entrega).where(Entrega.id_punto == punto.id_punto).limit(1)):
        raise PuntoEnUsoError
    db.session.delete(punto)
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise PuntoEnUsoError from exc
