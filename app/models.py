from __future__ import annotations

from flask_login import UserMixin
from sqlalchemy import CheckConstraint, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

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
