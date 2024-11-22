from src.core.equipo.validations import validar_formato_email


def validate_message(email):
    return validar_formato_email(email=email)


def get_schema_400():
    return {"error": "Parámetros inválidos o faltantes en la solicitud."}