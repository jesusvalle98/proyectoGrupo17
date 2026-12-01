from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    Date,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.punto_acopio import PuntoAcopio
    from app.models.retiro import Retiro
    from app.models.tipo_material import TipoMaterial
    from app.models.usuario import Usuario


class Entrega(Base):
    __tablename__ = "entrega"
    __table_args__ = (
        CheckConstraint("peso_kg > 0", name="ck_entrega_peso"),
        CheckConstraint(
            "estado IN ('almacenado', 'retirado')",
            name="ck_entrega_estado",
        ),
        CheckConstraint(
            "(estado = 'almacenado' AND id_retiro IS NULL) OR "
            "(estado = 'retirado' AND id_retiro IS NOT NULL)",
            name="ck_entrega_estado_retiro",
        ),
        Index("idx_entrega_fecha", "fecha"),
        Index("idx_entrega_estado", "estado"),
    )

    id_entrega: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    responsable: Mapped[str] = mapped_column(String(100), nullable=False)
    peso_kg: Mapped[Decimal] = mapped_column(
        Numeric(10, 2, asdecimal=True),
        nullable=False,
    )
    estado: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="almacenado",
        server_default=text("'almacenado'"),
    )
    id_punto: Mapped[int] = mapped_column(
        ForeignKey(
            "punto_acopio.id_punto",
            name="fk_entrega_punto",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    id_tipo: Mapped[int] = mapped_column(
        ForeignKey(
            "tipo_material.id_tipo",
            name="fk_entrega_tipo",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )
    id_retiro: Mapped[int | None] = mapped_column(
        ForeignKey(
            "retiro.id_retiro",
            name="fk_entrega_retiro",
            onupdate="RESTRICT",
            ondelete="RESTRICT",
        ),
        nullable=True,
    )
    id_usuario: Mapped[int] = mapped_column(
        ForeignKey(
            "usuario.id_usuario",
            name="fk_entrega_usuario",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    punto_acopio: Mapped["PuntoAcopio"] = relationship(back_populates="entregas")
    tipo_material: Mapped["TipoMaterial"] = relationship(back_populates="entregas")
    retiro: Mapped["Retiro | None"] = relationship(back_populates="entregas")
    registrado_por: Mapped["Usuario"] = relationship(back_populates="entregas")
