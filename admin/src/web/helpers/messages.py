from src.core.equipo.validations import validar_formato_email


def validate_message(title, email, description, status, created_at, closed_at): #checkear que valide bien
    valid_mail = validar_formato_email(email=email)
    required_params = [title, description, status, created_at, closed_at]
    exist_required_params = not all(required_params)
    return valid_mail and exist_required_params


def get_schema_400():
    return {"error": "Parámetros inválidos o faltantes en la solicitud."}