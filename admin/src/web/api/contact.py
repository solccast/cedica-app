from flask import Blueprint
from flask import request, jsonify
from src.web.helpers.captcha import verificar_recaptcha
bp_messages = Blueprint("messages", __name__, url_prefix="/messages")

@bp_messages.post('/')
def create():
    """ 

    """

    data = request.get_json()

    # Verificación del captcha
    recaptcha_token = data.get('recaptcha')
    if not recaptcha_token:
        return jsonify({'message': 'Es necesario el token Recaptcha'}), 400

    if not verificar_recaptcha(recaptcha_token):
        return jsonify({'message': 'Recaptcha invalido'}), 400
    
    #Lógica para el manejo del response
    message = data.get('message')

    return jsonify(message), 201


@bp_messages.get('/')
def index():
    messages = ['Hola', 'Mundo']
    return jsonify(messages), 200