from __future__ import annotations

from collections.abc import Callable
from functools import wraps
from typing import Any

from flask import abort, request
from flask_jwt_extended import get_jwt_identity

from app.extensions import db
from app.models import User


def get_json_object() -> dict[str, Any]:
    if not request.is_json:
        abort(400)
    data = request.get_json()
    if not isinstance(data, dict):
        abort(400)
    return data


def get_api_user() -> User:
    identity = get_jwt_identity()
    try:
        user_id = int(identity)
    except (TypeError, ValueError):
        abort(401)
    user = db.session.get(User, user_id)
    if user is None:
        abort(401)
    return user


def admin_required[F: Callable[..., Any]](view: F) -> F:
    @wraps(view)
    def wrapped(*args: Any, **kwargs: Any) -> Any:
        if get_api_user().rol != "admin":
            abort(403)
        return view(*args, **kwargs)

    return wrapped  # type: ignore[return-value]
