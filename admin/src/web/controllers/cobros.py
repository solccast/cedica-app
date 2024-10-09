from flask import Blueprint, request, jsonify, render_template, session, flash, redirect, url_for
from src.core.cobros.services import services
from src.core.cobros.validations.validations import validar_crear_cobro
from src.core.users.models.permiso import Permiso
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.services.services import obtener_usuario_email

"""Definición del blueprint."""
bp_cobros = Blueprint('cobros', __name__, url_prefix='/cobros')

"""
Ruta para obtener cobros.
Recibe los parámetros opcionales:
1. fecha_inicio: datetime.
2. fecha_fin: datetime.
3. medio_pago: Enum(MedioDePagoEnum).
4. nombre_recibido_por: string(120).
5. apellido_recibido_por: string(120).
6. sort_by: 'fecha_pago'.
7. order: 'asc'/'desc'.
"""
@bp_cobros.route('/', methods=['GET'])
@tiene_permiso('cobro_index')
def listar_cobros():

    """Se obtienen los parámetros de la petición."""
    query_params = request.args

    try:
        cobros = services.obtener_cobros(query_params)
        email = session.get('user')
        if email:
            usuario_actual = obtener_usuario_email(email)
        else:
            usuario_actual = None

        """Obtención de permisos del usuario actual."""
        permisos = []
        if usuario_actual:
            permisos = [permiso.nombre for permiso in usuario_actual.rol.permisos]

        """Renderización de la plantilla."""
        return render_template('cobros/listar_cobros.html', cobros=cobros, permisos=permisos)
    except Exception as error:
        return jsonify({"error": f"Error al obtener los cobros: {str(error)}"}), 500


"""
Ruta para eliminar un cobro.
Recibe los parámetros:
1. cobro_id: integer.
"""
@bp_cobros.route('/eliminar/<int:cobro_id>', methods=['POST'])
@tiene_permiso('cobro_destroy')
def eliminar_cobro(cobro_id):
    try:
        services.eliminar_cobro(cobro_id)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
        
    """Redirección al listado de cobros."""
    return redirect(url_for('cobros.listar_cobros'))










@bp_cobros.route('/buscar', methods=['GET'])
def buscar_cobros():
    return render_template('cobros/navegacion.html')  # La plantilla con el formulario