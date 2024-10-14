from flask import Blueprint, request, render_template, flash, redirect, url_for, session
from src.core.users.services import services
from src.core.users.validations import validations
from src.core.users.models.rol import Rol
from src.core.users.models.usuario import Usuario
from src.core.users.decorators.decorators import tiene_permiso, requiere_system_admin

"""Definición del blueprint."""
bp_usuarios = Blueprint('usuarios', __name__, url_prefix='/usuarios')

@bp_usuarios.route('/', methods=['GET'])
@tiene_permiso('user_index')
def listar_usuarios():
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
    query_params = request.args

    usuarios = services.obtener_usuarios(query_params)
    roles = services.obtener_roles()
    email = session.get('user')
    if email:
        usuario_actual = services.obtener_usuario_email(email)
    else:
        usuario_actual = None

    """Obtención de permisos del usuario actual."""
    permisos = []
    if usuario_actual:
        permisos = [permiso.nombre for permiso in usuario_actual.rol.permisos]

    """Renderización de la plantilla."""
    return render_template('usuarios/listar_usuarios.html', usuarios=usuarios, roles=roles, permisos=permisos, usuario_actual=usuario_actual)


@bp_usuarios.route('/crear', methods=['GET', 'POST'])
@tiene_permiso('user_new')
def crear_usuario():
    """
    Ruta para crear un usuario.
    Recibe los campos:
    1. email: string(120).
    2. alias: string(120).
    3. password: string(256).
    4. activo: boolean.
    5. rol_id: 1/2/3/4.
    """
    query_params = request.args.to_dict()
    if request.method == 'POST':
        data = {
            'email': request.form['email'],
            'alias': request.form['alias'],
            'password': request.form['password'],
            'activo': request.form['activo'] == 'true',
            'bloqueado': request.form['bloqueado'] == 'true',
            'rol_id': int(request.form['rol_id'])
        }
        try:
            validations.validar_crear_usuario(data)
            services.crear_usuario(data)

            """Redirección al listado de usuarios."""
            return redirect(url_for('usuarios.listar_usuarios', **query_params))
        except Exception as error:
            """Mensaje de error."""
            flash(f'{error}', 'danger')

            """En caso de haber un error se redirecciona al formulario de creación de usuarios."""
            return redirect(url_for('usuarios.crear_usuario', **query_params))

    """Renderización del formulario en caso de ser una petición GET."""
    return render_template('usuarios/crear_usuario.html', **query_params)


@bp_usuarios.route('/eliminar/<int:user_id>', methods=['POST'])
@tiene_permiso('user_destroy')
def eliminar_usuario(user_id):
    """
    Ruta para eliminar un usuario.
    Recibe los parámetros:
    1. user_id: integer.
    """
    try:
        services.eliminar_usuario(user_id)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
        
    """Redirección al listado de usuarios."""
    query_params = request.args.to_dict()
    return redirect(url_for('usuarios.listar_usuarios', **query_params))


@bp_usuarios.route('/bloquear_desbloquear/<int:user_id>', methods=['POST'])
@requiere_system_admin
def bloquear_desbloquear_usuario(user_id):
    """
    Ruta para bloquear/desbloquear un usuario.
    Recibe los campos:
    1. bloqueado: boolean.
    """
    try:
        """Conversión del campo a booleano."""
        bloqueado = request.form.get('bloqueado') == 'true'
        
        services.activar_bloquear_usuario(user_id, bloqueado)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
    
    """Redirección al listado de usuarios."""
    query_params = request.args.to_dict()
    return redirect(url_for('usuarios.listar_usuarios', **query_params))


@bp_usuarios.route('/asignar_rol/<int:user_id>', methods=['POST'])
@requiere_system_admin
def asignar_desasignar_rol(user_id):
    """
    Ruta para asignar/desasignar el rol a un usuario.
    Recibe los campos:
    1. email: string(120).
    2. alias: string(120).
    """
    try:
        """Verificación si se le asignó un rol o no."""
        rol_id = request.form.get('rol')
        asignar = rol_id != ""
        
        """En caso de que no tenga un rol se le envia el valor none."""
        services.gestionar_rol_usuario(user_id, rol_id if asignar else None, asignar)
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')

    """Redirección al listado de usuarios."""
    query_params = request.args.to_dict()
    return redirect(url_for('usuarios.listar_usuarios', **query_params))


@bp_usuarios.route('/actualizar/<int:user_id>', methods=['GET', 'POST'])
@tiene_permiso('user_update')
def actualizar_usuario(user_id):
    """
    Ruta para actualizar un usuario.
    Recibe los campos:
    1. email: string(120).
    2. alias: string(120).
    3. password: string(256).
    4. activo: boolean.
    5. rol_id: 1/2/3/4.
    Recibe los parámetros:
    1. user_id: integer.
    """
    usuario = services.obtener_usuario_id(user_id)
    query_params = request.args.to_dict()

    if request.method == 'POST':
        data = {
            'email': request.form['email'],
            'alias': request.form['alias'],
            'activo': request.form['activo'] == 'true',
            'bloqueado': request.form['bloqueado'] == 'true',
            'rol_id': int(request.form['rol_id'])
        }
        
        """Solo actualiza la contraseña en caso de que sea actualizada."""
        if request.form['password']:
            data['password'] = request.form['password']

        try:
            validations.validar_actualizar_usuario(user_id, data)
            services.actualizar_usuario(user_id, data)

            """Redirección al listado de usuarios."""
            return redirect(url_for('usuarios.listar_usuarios', **query_params))
        except Exception as error:
            """Mensaje de error."""
            flash(f'{error}', 'danger')

            """Redirección al formulario en caso de error."""
            return redirect(url_for('usuarios.actualizar_usuario', user_id=user_id, **query_params))

    """Renderización del formulario en caso de ser una petición GET."""
    return render_template('usuarios/actualizar_usuario.html', usuario=usuario, **query_params)