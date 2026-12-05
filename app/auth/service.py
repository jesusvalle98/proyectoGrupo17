from __future__ import annotations

from sqlalchemy import func, select
from werkzeug.security import check_password_hash

from app.extensions import db
from app.models import User


def authenticate_user(email: str, password: str) -> User | None:
    normalized_email = email.strip().lower()
    user = db.session.scalar(select(User).where(func.lower(User.email) == normalized_email))
    if user is None or not check_password_hash(user.password_hash, password):
        return None
    return user
