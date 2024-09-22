from flask import Blueprint, request, jsonify
from src.core.users.services import crud
from src.core.users.validations.crud import validar_crear_usuario, validar_actualizar_usuario

"""Definición del blueprint."""
usuarios = Blueprint('usuarios', __name__, url_prefix='/usuarios')

"""
Ruta para crear un usuario.
Recibe los campos:
1. data.email: string(120).
2. data.alias: string(120).
3. data.password: string(256).
4. data.activo: boolean.
5. data.rol_id: 1/2/3/4.
"""
@usuarios.route('/crear_usuario', methods=['POST'])
def crear_usuario():
    data = request.get_json()
    try:
        validar_crear_usuario(data)
        crud.crear_usuario(data)
        return jsonify({"message": "Usuario creado exitosamente."}), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


"""
Ruta para actualizar un usuario.
Recibe los campos:
1. data.email: string(120).
2. data.alias: string(120).
3. data.password: string(256).
4. data.activo: boolean.
5. data.rol_id: 1/2/3/4.
Recibe los parámetros:
1. user_id: integer.
"""
@usuarios.route('/<int:user_id>', methods=['PUT'])
def actualizar_usuario(user_id):
    data = request.get_json()
    try:
        validar_actualizar_usuario(user_id, data)
        crud.actualizar_usuario(user_id, data)
        return jsonify({"message": "Usuario actualizado exitosamente."}), 200
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


"""
Ruta para obtener usuarios.
Recibe los parámetros opcionales:
1. email: string(120).
2. activo: 'si'/'no'.
3. rol_id: 1/2/3/4.
4. sort_by: 'email'/'created_at'.
5. order: 'asc'/'desc'.
6. page: integer.
"""
@usuarios.route('/', methods=['GET'])
def obtener_usuarios():

    """Obtención de los usuarios."""
    query_params = request.args
    usuarios_paginados = crud.obtener_usuarios(query_params)
    
    """Conversión de los usuarios a diccionarios para un manejo más claro."""
    usuarios_data = [{
        "id": usuario.id,
        "email": usuario.email,
        "alias": usuario.alias,
        "activo": usuario.activo,
        "rol_id": usuario.rol_id,
        "bloqueado": usuario.bloqueado,
        "created_at": usuario.created_at
    } for usuario in usuarios_paginados.items]
    
    """Retorno de los usuarios incluyendo el total de usuarios, de páginas, y la página actual."""
    return jsonify({
        "usuarios": usuarios_data,
        "total": usuarios_paginados.total,
        "pages": usuarios_paginados.pages,
        "page": usuarios_paginados.page
    })


"""
Ruta para eliminar un usuario.
Recibe los parámetros:
1. user_id: integer.
"""
@usuarios.route('/<int:user_id>', methods=['DELETE'])
def eliminar_usuario(user_id):
    crud.eliminar_usuario(user_id)
    return jsonify({"message": "Usuario eliminado exitosamente."}), 200