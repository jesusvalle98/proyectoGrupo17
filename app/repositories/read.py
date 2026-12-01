from typing import Generic, TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.base import Base

ModelT = TypeVar("ModelT", bound=Base)


class ReadRepository(Generic[ModelT]):
    def __init__(self, session: Session, model: type[ModelT]) -> None:
        self._session = session
        self._model = model

    def get_by_id(self, entity_id: int) -> ModelT | None:
        return self._session.get(self._model, entity_id)

    def list_all(self) -> list[ModelT]:
        return list(self._session.scalars(select(self._model)))
