from flask import Blueprint, request, jsonify
from src.core.consulta.services.consulta_service import (
    crear_consulta,
    obtener_consulta_por_id,
    actualizar_consulta,
    eliminar_consulta_por_id,
    obtener_consultas
)

bp_consultas = Blueprint("consultas", __name__, url_prefix="/consultas")

@bp_consultas.get('/')
def index():
    """
    Listar consultas con filtros y ordenamiento.
    """
    estado = request.args.get('estado')  # Filtro opcional por estado
    orden = request.args.get('orden', 'asc')  # Orden por defecto ascendente
    consultas = obtener_consultas(estado=estado, orden=orden)
    return jsonify([consulta.to_dict() for consulta in consultas]), 200

@bp_consultas.get('/<int:id>')
def show(id):
    """
    Mostrar una consulta específica por ID.
    """
    consulta = obtener_consulta_por_id(id)
    return jsonify(consulta.to_dict()), 200

@bp_consultas.post('/')
def create():
    """
    Crear una nueva consulta.
    """
    datos = request.json  # Obtener datos enviados en la solicitud
    nueva_consulta = crear_consulta(datos)
    return jsonify(nueva_consulta.to_dict()), 201

@bp_consultas.put('/<int:id>')
def update(id):
    """
    Actualizar una consulta específica.
    """
    datos = request.json  # Obtener datos enviados en la solicitud
    consulta_actualizada = actualizar_consulta(id, datos)
    return jsonify(consulta_actualizada.to_dict()), 200

@bp_consultas.delete('/<int:id>')
def destroy(id):
    """
    Eliminar una consulta específica por ID.
    """
    eliminar_consulta_por_id(id)
    return '', 204