from datetime import timedelta

from flask_jwt_extended import create_access_token

from app.models import User


def create_user_token(user: User) -> str:
    return create_access_token(
        identity=str(user.id_usuario),
        expires_delta=timedelta(minutes=15),
    )
