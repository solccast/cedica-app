from src.core.board import list_messages, create_message
from flask import Blueprint, request, jsonify
from src.web.helpers.captcha import verificar_recaptcha
from src.web.helpers.messages import get_schema_400, validate_message
from src.web.schemas.message import message_schema, create_message_schema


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

    #git aVerificación del captcha
    recaptcha_token = data.get('recaptcha')
    if not recaptcha_token:
        return jsonify({'message': 'Es necesario el token Recaptcha'}), 400

    if not verificar_recaptcha(recaptcha_token):
        return jsonify({'message': 'Recaptcha invalido'}), 400
    
    #Lógica para el manejo del response
    title = data.get('title')
    email = data.get('email')
    description = data.get('description')
    status = data.get('status')
    created_at = data.get('created_at')
    closed_at = data.get('closed_at')
    if not validate_message(title=title, email=email, description=description, status=status, created_at=created_at, closed_at=closed_at):
        return jsonify(get_schema_400()), 400
    else:
        attrs = request.get_json()
        kwargs = create_message_schema.load(attrs)
        new_mssg = create_message(**kwargs)
        data = message_schema.dump(new_mssg)
    return jsonify(), 201