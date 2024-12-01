from flask import Blueprint, request, jsonify, render_template, session, flash, redirect, url_for
from src.core.cobros.services import services
from src.core.cobros.validations import validations
from src.core.users.models.permiso import Permiso
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.services.services import obtener_usuario_email, obtener_permisos_usuario
from datetime import datetime
from src.core.cobros.models.cobro import MedioDePagoEnum

"""Definición del blueprint."""
bp_cobros = Blueprint('cobros', __name__, url_prefix='/cobros')

@bp_cobros.route('/', methods=['GET'])
@tiene_permiso('cobros_index')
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
        validations.validar_filtro_fecha(query_params.get('fecha_inicio'), query_params.get('fecha_fin'))
        cobros = services.obtener_cobros(query_params)
        email = session.get('user')
        usuario_actual = obtener_usuario_email(email)
        system_admin = usuario_actual.rol.nombre == "System Admin"

        """Obtención de permisos del usuario actual."""
        permisos = obtener_permisos_usuario(email)

        """Obtención de los medios de pago."""
        medios = MedioDePagoEnum

        """Renderización de la plantilla."""
        return render_template('cobros/listar_cobros.html', cobros=cobros, permisos=permisos, system_admin=system_admin, medios=medios)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')

    """Redirección al listado de cobros."""
    return redirect(url_for('cobros.listar_cobros'))


@bp_cobros.route('/eliminar/<int:cobro_id>', methods=['POST'])
@tiene_permiso('cobros_destroy')
def eliminar_cobro(cobro_id):
    """
    Ruta para eliminar un cobro.
    Recibe los parámetros:
    1. cobro_id: integer.
    """
    query_params = request.args.to_dict()
    try:
        cobro = validations.validar_eliminar_cobro(cobro_id)
        services.eliminar_cobro(cobro)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
        
    """Redirección al listado de cobros."""
    return redirect(url_for('cobros.listar_cobros', **query_params))


@bp_cobros.route('/cobros/actualizar/<int:cobro_id>', methods=['GET', 'POST'])
@tiene_permiso('cobros_update')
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
    7. tiene_deuda: checkbox.
    Recibe los parámetros:
    1. cobro_id: integer.
    """
    query_params = request.args.to_dict()
    cobro = services.obtener_cobro(cobro_id)

    if request.method == 'POST':
        try:
            data = {
                'fecha_pago': request.form.get('fecha_pago'),
                'medio_pago': request.form.get('medio_pago'),
                'monto': request.form.get('monto'),
                'observaciones': request.form.get('observaciones'),
                'recibido_por_id': request.form.get('recibido_por_id'),
                'amazona_id': request.form.get('amazona_id'),
                'tiene_deuda': request.form.get('tiene_deuda') == 'on'
            }

            validations.validar_actualizar_cobro(data)
            services.actualizar_cobro(cobro, data)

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

    """Obtención del amazona asociado al cobro."""
    amazona = services.obtener_amazona(cobro_id)

    """Obtención de los medios de pago."""
    medios = MedioDePagoEnum

    return render_template('cobros/actualizar_cobro.html', cobro=cobro, miembros=miembros, amazonas=amazonas, amazona=amazona, medios=medios, **query_params)


@bp_cobros.route('/crear', methods=['GET', 'POST'])
@tiene_permiso('cobros_create')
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
        try:
            data = {
                'medio_pago': request.form.get('medio_pago'),
                'monto': request.form.get('monto'),
                'observaciones': request.form.get('observaciones'),
                'recibido_por_id': request.form.get('recibido_por_id'),
                'amazona_id': request.form.get('amazona_id'),
                'tiene_deuda': request.form.get('tiene_deuda') == 'on'
            }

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
    amazonas = services.obtener_amazonas_sin_cobro_mes_actual()

    """Obtención de los medios de pago."""
    medios = MedioDePagoEnum

    """Renderización del formulario en caso de ser una petición GET."""
    return render_template('cobros/crear_cobro.html', miembros=miembros, amazonas=amazonas, medios=medios, **query_params)