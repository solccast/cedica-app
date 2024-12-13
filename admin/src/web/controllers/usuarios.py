from flask import Blueprint, request, render_template, flash, redirect, url_for, jsonify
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
    2. bloqueado: 'si'/'no'.
    3. rol_id: 1/2/3/4.
    4. sort_by: 'email'/'created_at'.
    5. order: 'asc'/'desc'.
    6. page: integer.
    """
    query_params = request.args

    try:
        validations.validar_filtros_usuarios(query_params)
        usuarios = services.obtener_usuarios(query_params)
        roles = services.obtener_roles()

        """Renderización de la plantilla."""
        return render_template('usuarios/listar_usuarios.html', usuarios=usuarios, roles=roles, action='usuarios.listar_usuarios')
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')

    """Redirección al listado de usuarios."""
    return redirect(url_for('usuarios.listar_usuarios'))

@bp_usuarios.route('/crear', methods=['GET', 'POST'])
@tiene_permiso('user_new')
def crear_usuario():
    """
    Ruta para crear un usuario.
    Recibe los campos:
    1. email: string(120).
    2. alias: string(120).
    3. password: string(256).
    4. bloqueado: boolean.
    5. rol_id: 1/2/3/4.
    """
    query_params = request.args.to_dict()
    roles = services.obtener_roles()
    if request.method == 'POST':
        try:
            data = {
                'email': request.form.get('email'),
                'alias': request.form.get('alias'),
                'password': request.form.get('password'),
                'bloqueado': request.form.get('bloqueado'),
                'rol_id': request.form.get('rol_id')
            }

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
    return render_template('usuarios/crear_usuario.html', roles=roles, **query_params)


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
        data = {
            'bloqueado': request.form.get('bloqueado')
        }

        usuario = validations.validar_id_usuario(user_id)
        validations.validar_bloquear_desbloquear_usuario(usuario, data)
        services.activar_bloquear_usuario(usuario, data['bloqueado'])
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
    1. user_id: integer.
    """
    try:
        data = {
            'rol_id': request.form.get('rol')
        }

        usuario = validations.validar_id_usuario(user_id)
        validations.validar_rol(data)
        services.gestionar_rol_usuario(usuario, data['rol_id'])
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
    4. bloqueado: boolean.
    5. rol_id: 1/2/3/4.
    Recibe los parámetros:
    1. user_id: integer.
    """

    query_params = request.args.to_dict()
    roles = services.obtener_roles()
    try:
        usuario = validations.validar_id_usuario(user_id)
    except ValueError as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
        return redirect(url_for('usuarios.listar_usuarios', **query_params))

    if request.method == 'POST':
        data = {
            'email': request.form.get('email'),
            'alias': request.form.get('alias'),
            'bloqueado': request.form.get('bloqueado'),
            'rol_id': request.form.get('rol_id')
        }
        
        """Solo actualiza la contraseña en caso de que sea actualizada."""
        if request.form['password']:
            data['password'] = request.form['password']

        try:
            validations.validar_actualizar_usuario(user_id, data)
            services.actualizar_usuario(usuario, data)

            """Redirección al listado de usuarios."""
            return redirect(url_for('usuarios.listar_usuarios', **query_params))
        except Exception as error:
            """Mensaje de error."""
            flash(f'{error}', 'danger')

            """Redirección al formulario en caso de error."""
            return redirect(url_for('usuarios.actualizar_usuario', user_id=user_id, **query_params))

    """Renderización del formulario en caso de ser una petición GET."""
    return render_template('usuarios/actualizar_usuario.html', roles= roles, usuario=usuario, **query_params, action='usuarios.actualizar_usuario')


@bp_usuarios.route('/pendientes', methods=['GET'])
@tiene_permiso('user_accept')
def listar_usuarios_pendientes():
    """
    Ruta para obtener usuarios pendientes.
    Recibe los parámetros opcionales:
    1. email: string(120).
    2. sort_by: 'email'/'created_at'.
    3. order: 'asc'/'desc'.
    4. page: integer.
    """
    query_params = request.args.to_dict()
    query_params['aprobado'] = False

    usuarios = services.obtener_usuarios(query_params)
    
    roles = services.obtener_roles()

    """Renderización de la plantilla."""
    return render_template('usuarios/listar_usuarios.html', usuarios=usuarios, roles=roles, action='usuarios.listar_usuarios_pendientes')


@bp_usuarios.route('/aprobar/<int:user_id>', methods=['POST', 'GET'])
@tiene_permiso('user_accept')
def aprobar_usuario(user_id):
    """
    Ruta para aprobar un usuario.
    Recibe los parámetros:
    1. user_id: integer.
    """
    user = services.obtener_usuario_id(user_id)
    query_params = request.args.to_dict()
    if user and not user.aprobado: 
        roles = services.obtener_roles()
        if request.method == 'POST':
            try:    
                data = request.form.to_dict()
                data['aprobado'] = True

                validations.validar_actualizar_usuario(user_id, data)
                services.actualizar_usuario(user, data)
                flash("Usuario aprobado exitosamente.", "success")
                
                """Redirección al listado de usuarios."""
                return redirect(url_for('usuarios.listar_usuarios_pendientes', **query_params))

            except Exception as error:
                """Mensaje de error."""
                flash(f'{error}', 'danger')
                """Redirección al formulario en caso de error."""

                return redirect(url_for('usuarios.actualizar_usuario', roles = roles, usuario=user, **query_params, action='usuarios.aprobar_usuario'))
        else:
            
            return render_template('usuarios/actualizar_usuario.html', roles=roles, usuario=user, action='usuarios.aprobar_usuario')
    else:
        flash("El usuario no pertenece al listado de usuarios actual", "danger")
        return redirect(url_for('usuarios.listar_usuarios_pendientes', **query_params))
    

@bp_usuarios.route('/rechazar/<int:user_id>', methods=['POST'])
@tiene_permiso('user_accept')
def rechazar_usuario(user_id):
    """
    Ruta para rechazar un usuario.
    Recibe los parámetros:
    1. user_id: integer.
    """
    try:
        services.eliminar_usuario(user_id)
        flash("Usuario rechazado exitosamente.", "success")
    except Exception as error:
        """Mensaje de error."""
        flash(f'{error}', 'danger')
        
    """Redirección al listado de usuarios."""
    query_params = request.args.to_dict()
    return redirect(url_for('usuarios.listar_usuarios_pendientes', **query_params))