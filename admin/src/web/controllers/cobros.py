from flask import Blueprint, request, jsonify, render_template, session, flash, redirect, url_for
from src.core.cobros.services import services
from src.core.cobros.validations import validations
from src.core.users.models.permiso import Permiso
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.services.services import obtener_usuario_email
from datetime import datetime
from src.core.cobros.models.cobro import MedioDePagoEnum

"""Definición del blueprint."""
bp_cobros = Blueprint('cobros', __name__, url_prefix='/cobros')

@bp_cobros.route('/', methods=['GET'])
@tiene_permiso('cobro_index')
def listar_cobros():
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


@bp_cobros.route('/eliminar/<int:cobro_id>', methods=['POST'])
@tiene_permiso('cobro_destroy')
def eliminar_cobro(cobro_id):
    """
    Ruta para eliminar un cobro.
    Recibe los parámetros:
    1. cobro_id: integer.
    """
    query_params = request.args.to_dict()
    try:
        services.eliminar_cobro(cobro_id)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
        
    """Redirección al listado de cobros."""
    return redirect(url_for('cobros.listar_cobros', **query_params))


@bp_cobros.route('/cobros/actualizar/<int:cobro_id>', methods=['GET', 'POST'])
@tiene_permiso('cobro_update')
def actualizar_cobro(cobro_id):
    """
    Ruta para actualizar un cobro.
    Recibe los campos:
    1. fecha_pago: string.
    2. medio_pago: Enum(MedioDePagoEnum).
    3. monto: float.
    4. observaciones: text.
    5. recibido_por_id: integer.
    6. amazona_id: integer.
    Recibe los parámetros:
    1. cobro_id: integer.
    """
    query_params = request.args.to_dict()
    cobro = services.obtener_cobro(cobro_id)

    if request.method == 'POST':
        data = {
            'fecha_pago': datetime.strptime(request.form.get('fecha_pago'), '%Y-%m-%dT%H:%M'),
            'medio_pago': request.form.get('medio_pago'),
            'monto': float(request.form.get('monto')),
            'observaciones': request.form.get('observaciones'),
            'recibido_por_id': int(request.form.get('recibido_por_id')),
            'amazona_id': int(request.form.get('amazona_id')),
        }
        try:
            validations.validar_actualizar_cobro(data)
            services.actualizar_cobro(cobro_id, data)

            """Redirección al listado de cobros."""
            return redirect(url_for('cobros.listar_cobros', **query_params))
        except ValueError as error:
            """Mensaje de error."""
            flash(f'{error}', 'danger')

            """Redirección al formulario en caso de error."""
            return redirect(url_for('cobros.actualizar_cobro', cobro_id=cobro_id, **query_params))

    """Obtención de la lista de miembros."""
    miembros = services.obtener_miembros()

    """Obtención de la lista de amazonas."""
    amazonas = services.obtener_amazonas()

    return render_template('cobros/actualizar_cobro.html', cobro=cobro, miembros=miembros, amazonas=amazonas, **query_params)


@bp_cobros.route('/crear', methods=['GET', 'POST'])
@tiene_permiso('cobro_new')
def crear_cobro():
    """
    Ruta para crear un cobro.
    Recibe los campos:
    1. medio_pago: Enum(MedioDePagoEnum).
    2. monto: float.
    3. observaciones: text.
    4. recibido_por_id: integer.
    5. amazona_id: integer.
    6. tiene_deuda: checkbox.
    """
    query_params = request.args.to_dict()
    if request.method == 'POST':
        data = {
            'medio_pago': request.form['medio_pago'],
            'monto': float(request.form['monto']),
            'observaciones': request.form['observaciones'],
            'recibido_por_id': int(request.form['recibido_por_id']),
            'amazona_id': int(request.form['amazona_id']),
            'tiene_deuda': request.form.get('tiene_deuda') == 'on'
        }
        
        try:
            validations.validar_crear_cobro(data)
            services.crear_cobro(data)

            """Redirección al listado de cobros."""
            return redirect(url_for('cobros.listar_cobros', **query_params))
        
        except Exception as error:
            """Mensaje de error."""
            flash(f'{error}', 'danger')

            """En caso de haber un error se redirecciona al formulario de creación de cobros."""
            return redirect(url_for('cobros.crear_cobro', **query_params))

    """Obtención de la lista de miembros."""
    miembros = services.obtener_miembros()

    """Obtención de la lista de amazonas."""
    amazonas = services.obtener_amazonas()

    """Renderización del formulario en caso de ser una petición GET."""
    return render_template('cobros/crear_cobro.html', miembros=miembros, amazonas=amazonas, **query_params)







@bp_cobros.route('/buscar', methods=['GET'])
def buscar_cobros():

    email = session.get('user')
    if email:
        usuario_actual = obtener_usuario_email(email)
    else:
        usuario_actual = None

    """Obtención de permisos del usuario actual."""
    permisos = []
    if usuario_actual:
        permisos = [permiso.nombre for permiso in usuario_actual.rol.permisos]

    return render_template('cobros/navegacion.html', permisos=permisos)  # La plantilla con el formulario