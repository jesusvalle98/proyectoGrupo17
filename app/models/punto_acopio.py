from typing import TYPE_CHECKING

from sqlalchemy import Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.entrega import Entrega


class PuntoAcopio(Base):
    __tablename__ = "punto_acopio"
    __table_args__ = (UniqueConstraint("nombre", name="uq_punto_nombre"),)

    id_punto: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    direccion: Mapped[str] = mapped_column(String(200), nullable=False)

    entregas: Mapped[list["Entrega"]] = relationship(
        back_populates="punto_acopio",
        passive_deletes="all",
    )
