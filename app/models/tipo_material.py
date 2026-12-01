from typing import TYPE_CHECKING

from sqlalchemy import Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.entrega import Entrega


class TipoMaterial(Base):
    __tablename__ = "tipo_material"
    __table_args__ = (UniqueConstraint("nombre", name="uq_tipo_nombre"),)

    id_tipo: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(50), nullable=False)

    entregas: Mapped[list["Entrega"]] = relationship(
        back_populates="tipo_material",
        passive_deletes="all",
    )
