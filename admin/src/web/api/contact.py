from flask import Blueprint, request, jsonify
from src.web.helpers.captcha import verificar_recaptcha
from src.web.helpers.messages import get_schema_400
from src.web.schemas.message import message_schema, create_message_schema, message_response_schema
from src.core.consulta.services.consulta_service import crear_consulta
from src.core.equipo.validations import validar_formato_email

bp_messages = Blueprint("messages", __name__, url_prefix="/messages")

@bp_messages.post('/')
def create():
    """Función que crea y valida un mensaje del portal público."""

    data = request.get_json()        
    recaptcha_token = data.get('recaptcha')

    """Validación del captcha."""
    if not recaptcha_token:
        return jsonify({'message': 'Es necesario el token Recaptcha'}), 400

    if not verificar_recaptcha(recaptcha_token):
        return jsonify({'message': 'Recaptcha invalido'}), 400
    
    """Validación del fórmato del email y de los tipos de datos."""
    
    data.pop('recaptcha', None)
    data.pop('status', None)
    errors = create_message_schema.validate(data)
    valid_mail =  validar_formato_email(email=data.get('email'))
    if errors or not valid_mail:
        return jsonify(get_schema_400()), 400
    """Guardo consulta válida y envío respuesta a frontend."""
    kwargs = create_message_schema.load(data)
    new_mssg = crear_consulta(**kwargs)
    data = message_response_schema.dump(new_mssg)
    return jsonify(data), 201