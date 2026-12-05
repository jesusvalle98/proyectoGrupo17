import re

from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def valid_email(_form: FlaskForm, field: StringField) -> None:
    if field.data and not EMAIL_PATTERN.fullmatch(field.data.strip()):
        raise ValidationError("Introduce un correo electrónico válido.")


class LoginForm(FlaskForm):
    email = StringField(
        "Correo electrónico",
        validators=[DataRequired(), Length(max=120), valid_email],
    )
    password = PasswordField("Contraseña", validators=[DataRequired()])
    submit = SubmitField("Iniciar sesión")
