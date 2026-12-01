from datetime import date
from typing import TYPE_CHECKING

from sqlalchemy import Date, ForeignKey, Index, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.entrega import Entrega
    from app.models.usuario import Usuario


class Retiro(Base):
    __tablename__ = "retiro"
    __table_args__ = (Index("idx_retiro_fecha", "fecha_retiro"),)

    id_retiro: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    fecha_retiro: Mapped[date] = mapped_column(Date, nullable=False)
    destino: Mapped[str] = mapped_column(String(150), nullable=False)
    id_usuario: Mapped[int] = mapped_column(
        ForeignKey(
            "usuario.id_usuario",
            name="fk_retiro_usuario",
            onupdate="CASCADE",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    usuario: Mapped["Usuario"] = relationship(back_populates="retiros")
    entregas: Mapped[list["Entrega"]] = relationship(
        back_populates="retiro",
        passive_deletes="all",
    )
