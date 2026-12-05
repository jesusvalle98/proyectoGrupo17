from __future__ import annotations

import re

from flask import Response, current_app, jsonify
from flask_jwt_extended import create_access_token, jwt_required

from app.api import api_bp
from app.api.helpers import get_api_user, get_json_object
from app.auth.service import authenticate_user

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@api_bp.post("/auth/login")
def api_login() -> tuple[Response, int]:
    data = get_json_object()
    email = data.get("email")
    password = data.get("password")
    if (
        not isinstance(email, str)
        or not EMAIL_PATTERN.fullmatch(email.strip())
        or not isinstance(password, str)
        or not password
    ):
        return (
            jsonify(
                error={
                    "code": "VALIDATION_ERROR",
                    "message": "Los datos enviados no son válidos",
                    "fields": {"credentials": "Correo electrónico y contraseña son requeridos"},
                }
            ),
            422,
        )

    user = authenticate_user(email, password)
    if user is None:
        return (
            jsonify(
                error={
                    "code": "UNAUTHENTICATED",
                    "message": "Correo o contraseña incorrectos",
                }
            ),
            401,
        )

    token = create_access_token(identity=str(user.id_usuario))
    response = jsonify(
        access_token=token,
        token_type="Bearer",
        expires_in=int(current_app.config["JWT_ACCESS_TOKEN_EXPIRES"].total_seconds()),
        user=user.to_public_dict(),
    )
    response.headers["Cache-Control"] = "no-store"
    return response, 200


@api_bp.get("/auth/me")
@jwt_required()
def api_me() -> tuple[Response, int]:
    return jsonify(user=get_api_user().to_public_dict()), 200
