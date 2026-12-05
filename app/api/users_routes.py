from __future__ import annotations

from flask import Response, jsonify
from flask_jwt_extended import jwt_required

from app.admin.service import (
    InvalidRoleError,
    LastAdministratorError,
    UserNotFoundError,
    list_users,
    update_user_role,
)
from app.api import api_bp
from app.api.helpers import admin_required, get_json_object


@api_bp.get("/usuarios")
@jwt_required()
@admin_required
def api_list_users() -> tuple[Response, int]:
    response: Response = jsonify(items=[user.to_public_dict() for user in list_users()])
    return response, 200


@api_bp.put("/usuarios/<int:user_id>")
@jwt_required()
@admin_required
def api_update_user(user_id: int) -> tuple[Response, int]:
    data = get_json_object()
    if set(data) != {"rol"} or not isinstance(data.get("rol"), str):
        return (
            jsonify(
                error={
                    "code": "VALIDATION_ERROR",
                    "message": "Los datos enviados no son válidos",
                    "fields": {"rol": "Envía únicamente el rol del usuario"},
                }
            ),
            422,
        )
    try:
        user = update_user_role(user_id, data["rol"])
    except UserNotFoundError:
        return jsonify(error={"code": "NOT_FOUND", "message": "Usuario no encontrado"}), 404
    except InvalidRoleError:
        return (
            jsonify(
                error={
                    "code": "VALIDATION_ERROR",
                    "message": "Los datos enviados no son válidos",
                    "fields": {"rol": "Debe ser admin u operador"},
                }
            ),
            422,
        )
    except LastAdministratorError:
        return (
            jsonify(
                error={
                    "code": "CONFLICT",
                    "message": "Debe existir al menos un usuario administrador",
                }
            ),
            409,
        )
    return jsonify(user=user.to_public_dict()), 200
