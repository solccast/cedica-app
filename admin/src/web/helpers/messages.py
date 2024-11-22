from src.core.equipo.validations import validar_formato_email


def validate_message(title, email, description):
    valid_mail = validar_formato_email(email=email)
    return valid_mail and title not in ["", None] or description not in ["", None]


def get_schema_400():
    return {"error": "Parámetros inválidos o faltantes en la solicitud."}