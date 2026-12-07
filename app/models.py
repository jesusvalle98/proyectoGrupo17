from __future__ import annotations

from flask_login import UserMixin
from sqlalchemy import CheckConstraint, Date, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.extensions import db


class User(UserMixin, db.Model):
    __tablename__ = "usuario"
    __table_args__ = (
        UniqueConstraint("email", name="uq_usuario_email"),
        CheckConstraint("rol IN ('admin', 'operador')", name="ck_usuario_rol"),
    )

    id_usuario: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[str] = mapped_column(String(20), nullable=False, default="operador")

    def get_id(self) -> str:
        return str(self.id_usuario)

    def to_public_dict(self) -> dict[str, int | str]:
        return {
            "id": self.id_usuario,
            "nombre": self.nombre,
            "email": self.email,
            "rol": self.rol,
        }


class PuntoAcopio(db.Model):
    __tablename__ = "punto_acopio"
    __table_args__ = (UniqueConstraint("nombre", name="uq_punto_nombre"),)

    id_punto: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    direccion: Mapped[str] = mapped_column(String(200), nullable=False)
    entregas: Mapped[list["Entrega"]] = relationship(back_populates="punto")


class TipoMaterial(db.Model):
    __tablename__ = "tipo_material"
    __table_args__ = (UniqueConstraint("nombre", name="uq_tipo_nombre"),)

    id_tipo: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), nullable=False)
    entregas: Mapped[list["Entrega"]] = relationship(back_populates="tipo")


class Retiro(db.Model):
    __tablename__ = "retiro"

    id_retiro: Mapped[int] = mapped_column(primary_key=True)
    fecha_retiro: Mapped[object] = mapped_column(Date, nullable=False)
    destino: Mapped[str] = mapped_column(String(150), nullable=False)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario", ondelete="RESTRICT"), nullable=False)
    entregas: Mapped[list["Entrega"]] = relationship(back_populates="retiro")


class Entrega(db.Model):
    __tablename__ = "entrega"
    __table_args__ = (
        CheckConstraint("peso_kg > 0", name="ck_entrega_peso"),
        CheckConstraint("estado IN ('almacenado', 'retirado')", name="ck_entrega_estado"),
        CheckConstraint("(estado = 'almacenado' AND id_retiro IS NULL) OR (estado = 'retirado' AND id_retiro IS NOT NULL)", name="ck_entrega_estado_retiro"),
    )

    id_entrega: Mapped[int] = mapped_column(primary_key=True)
    fecha: Mapped[object] = mapped_column(Date, nullable=False)
    responsable: Mapped[str] = mapped_column(String(100), nullable=False)
    peso_kg: Mapped[object] = mapped_column(Numeric(10, 2), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="almacenado")
    id_punto: Mapped[int] = mapped_column(ForeignKey("punto_acopio.id_punto", ondelete="RESTRICT"), nullable=False)
    id_tipo: Mapped[int] = mapped_column(ForeignKey("tipo_material.id_tipo", ondelete="RESTRICT"), nullable=False)
    id_retiro: Mapped[int | None] = mapped_column(ForeignKey("retiro.id_retiro", ondelete="RESTRICT"), nullable=True)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario", ondelete="RESTRICT"), nullable=False)
    punto: Mapped[PuntoAcopio] = relationship(back_populates="entregas")
    tipo: Mapped[TipoMaterial] = relationship(back_populates="entregas")
    retiro: Mapped[Retiro | None] = relationship(back_populates="entregas")
