from __future__ import annotations

from sqlalchemy import select

from app.extensions import db
from app.models import User

VALID_ROLES = {"admin", "operador"}


class UserNotFoundError(Exception):
    pass


class InvalidRoleError(Exception):
    pass


class LastAdministratorError(Exception):
    pass


def list_users() -> list[User]:
    return list(db.session.scalars(select(User).order_by(User.id_usuario.asc())).all())


def update_user_role(user_id: int, role: str) -> User:
    if role not in VALID_ROLES:
        raise InvalidRoleError

    admin_ids = db.session.scalars(
        select(User.id_usuario)
        .where(User.rol == "admin")
        .order_by(User.id_usuario.asc())
        .with_for_update()
    ).all()
    user = db.session.scalar(select(User).where(User.id_usuario == user_id).with_for_update())
    if user is None:
        db.session.rollback()
        raise UserNotFoundError
    if user.rol == "admin" and role != "admin" and len(admin_ids) <= 1:
        db.session.rollback()
        raise LastAdministratorError

    user.rol = role
    db.session.commit()
    return user
