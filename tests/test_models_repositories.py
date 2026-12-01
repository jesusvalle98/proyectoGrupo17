from collections.abc import Iterator
from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy import Date, Numeric, create_engine, event, inspect
from sqlalchemy.orm import Session

from app.models import Base, Entrega, PuntoAcopio, Retiro, TipoMaterial, Usuario
from app.repositories import ReadRepository, WriteRepository


@pytest.fixture
def session() -> Iterator[Session]:
    engine = create_engine("sqlite+pysqlite:///:memory:")

    @event.listens_for(engine, "connect")
    def enable_foreign_keys(connection, _):
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(engine)
    with Session(engine) as test_session:
        yield test_session
    Base.metadata.drop_all(engine)
    engine.dispose()


def test_models_match_schema_table_and_column_names():
    expected_columns = {
        "usuario": ["id_usuario", "nombre", "email", "password_hash", "rol"],
        "punto_acopio": ["id_punto", "nombre", "direccion"],
        "tipo_material": ["id_tipo", "nombre"],
        "retiro": ["id_retiro", "fecha_retiro", "destino", "id_usuario"],
        "entrega": [
            "id_entrega",
            "fecha",
            "responsable",
            "peso_kg",
            "estado",
            "id_punto",
            "id_tipo",
            "id_retiro",
            "id_usuario",
        ],
    }

    assert set(Base.metadata.tables) == set(expected_columns)
    for table_name, columns in expected_columns.items():
        assert list(Base.metadata.tables[table_name].columns.keys()) == columns

    assert isinstance(Entrega.__table__.c.fecha.type, Date)
    weight_type = Entrega.__table__.c.peso_kg.type
    assert isinstance(weight_type, Numeric)
    assert (weight_type.precision, weight_type.scale) == (10, 2)


def test_models_define_foreign_keys_and_relationships():
    foreign_keys = {
        foreign_key.constraint.name: foreign_key
        for table in Base.metadata.tables.values()
        for foreign_key in table.foreign_keys
    }

    assert set(foreign_keys) == {
        "fk_retiro_usuario",
        "fk_entrega_punto",
        "fk_entrega_tipo",
        "fk_entrega_retiro",
        "fk_entrega_usuario",
    }
    assert foreign_keys["fk_retiro_usuario"].ondelete == "RESTRICT"
    assert foreign_keys["fk_entrega_retiro"].onupdate == "RESTRICT"
    assert set(inspect(Entrega).relationships.keys()) == {
        "punto_acopio",
        "tipo_material",
        "retiro",
        "registrado_por",
    }


def test_model_relationships_preserve_dates_and_decimal_weights(session: Session):
    usuario = Usuario(
        nombre="Ana Pérez",
        email="ana@example.test",
        password_hash="hash",
        rol="operador",
    )
    punto = PuntoAcopio(nombre="Acopio Central", direccion="Calle 1")
    material = TipoMaterial(nombre="Papel")
    retiro = Retiro(
        fecha_retiro=date(2026, 11, 30),
        destino="Planta de reciclaje",
        usuario=usuario,
    )
    entrega = Entrega(
        fecha=date(2026, 11, 29),
        responsable="Luis",
        peso_kg=Decimal("12.35"),
        estado="retirado",
        punto_acopio=punto,
        tipo_material=material,
        retiro=retiro,
        registrado_por=usuario,
    )
    session.add(entrega)
    session.flush()
    session.expire_all()

    loaded_delivery = session.get(Entrega, entrega.id_entrega)

    assert loaded_delivery is not None
    assert loaded_delivery.fecha == date(2026, 11, 29)
    assert isinstance(loaded_delivery.peso_kg, Decimal)
    assert loaded_delivery.peso_kg == Decimal("12.35")
    assert loaded_delivery.punto_acopio.nombre == "Acopio Central"
    assert loaded_delivery.tipo_material.nombre == "Papel"
    assert loaded_delivery.retiro.destino == "Planta de reciclaje"
    assert loaded_delivery.registrado_por.email == "ana@example.test"


def test_read_and_write_repositories_are_separated(session: Session):
    writer = WriteRepository(session)
    reader = ReadRepository(session, Usuario)
    usuario = writer.add(
        Usuario(
            nombre="Ana Pérez",
            email="ana@example.test",
            password_hash="hash",
        )
    )

    assert reader.get_by_id(usuario.id_usuario) is usuario
    assert reader.list_all() == [usuario]

    writer.delete(usuario)

    assert reader.get_by_id(usuario.id_usuario) is None
