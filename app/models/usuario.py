from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.entrega import Entrega
    from app.models.retiro import Retiro


class Usuario(Base):
    __tablename__ = "usuario"
    __table_args__ = (
        UniqueConstraint("email", name="uq_usuario_email"),
        CheckConstraint(
            "rol IN ('admin', 'operador')",
            name="ck_usuario_rol",
        ),
    )

    id_usuario: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(120), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    rol: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="operador",
        server_default="'operador'",
    )

    retiros: Mapped[list["Retiro"]] = relationship(
        back_populates="usuario",
        passive_deletes="all",
    )
    entregas: Mapped[list["Entrega"]] = relationship(
        back_populates="registrado_por",
        passive_deletes="all",
    )
