from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import Entrega, TipoMaterial


class MaterialEnUsoError(Exception):
    pass


class MaterialDuplicadoError(Exception):
    pass


def listar_materiales() -> list[TipoMaterial]:
    return list(db.session.scalars(select(TipoMaterial).order_by(TipoMaterial.nombre)).all())


def obtener_material(id_tipo: int) -> TipoMaterial | None:
    return db.session.get(TipoMaterial, id_tipo)


def guardar_material(material: TipoMaterial, nombre: str) -> None:
    material.nombre = nombre
    db.session.add(material)
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise MaterialDuplicadoError from exc


def eliminar_material(material: TipoMaterial) -> None:
    if db.session.scalar(select(Entrega.id_entrega).where(Entrega.id_tipo == material.id_tipo).limit(1)):
        raise MaterialEnUsoError
    db.session.delete(material)
    try:
        db.session.commit()
    except IntegrityError as exc:
        db.session.rollback()
        raise MaterialEnUsoError from exc
