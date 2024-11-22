from src.core.board import list_messages
from flask import Blueprint, request, jsonify
from src.web.helpers.captcha import verificar_recaptcha
from src.web.helpers.messages import get_schema_400
from src.web.schemas.message import message_schema, create_message_schema
from src.core.consulta.services.consulta_service import crear_consulta
from src.core.equipo.validations import validar_formato_email

bp_messages = Blueprint("messages", __name__, url_prefix="/messages")


@bp_messages.get('/')
def index():
    """Obtiene un listado con los mensajes que se generan en el portal público y los sirve en la app privada"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    messages = list_messages(num_page=page, per_page=per_page)
    return #render_template(template_modulo_3_public.html, messages=messages)


@bp_messages.post('/')
def create():
    """ Función que crea y valida un mensaje del portal público"""

    data = request.get_json()

    #Verificación del captcha
    recaptcha_token = data.get('recaptcha')
    if not recaptcha_token:
        return jsonify({'message': 'Es necesario el token Recaptcha'}), 400

    if not verificar_recaptcha(recaptcha_token):
        return jsonify({'message': 'Recaptcha invalido'}), 400
    
    email = data.get('email')
    errors = create_message_schema.validate(data)
    ok = email and validar_formato_email(email=email)
    if errors or not ok:    #Hubo errores o el correo no es valido
        return jsonify(get_schema_400()), 400
    else:
        kwargs = create_message_schema.load(data)
        new_mssg = crear_consulta(**kwargs)
        data = message_schema.dump(new_mssg)
    return jsonify(data), 201