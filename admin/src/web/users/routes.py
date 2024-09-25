from flask import Blueprint, request, render_template
from src.core.users.services.services import obtener_usuarios

# Definición del blueprint.
usuarios = Blueprint('usuarios', __name__, url_prefix='/usuarios')

@usuarios.route('/', methods=['GET'])
def listar_usuarios():
    # Obtener los parámetros de búsqueda y ordenamiento de la consulta.
    query_params = request.args
    
    # Llamar al servicio para obtener los usuarios.
    usuarios_paginados = obtener_usuarios(query_params)

    # Pasar los datos a la plantilla y renderizarla.
    return render_template('listar_usuarios.html', usuarios=usuarios_paginados)