from functools import wraps
from flask import redirect, url_for, session, flash
from src.core.users.models.usuario import Usuario
from src.core.users.services.services import obtener_permisos_usuario, obtener_usuario_email, obtener_usuario_id
from src.web.controllers.auth import bp_auth

def tiene_permiso(permiso):
    """Decorador para verificar si el usuario cumple con los permisos o es system_admin."""
    def decorador(f):
        @wraps(f)
        def funcion_decorada(*args, **kwargs):
            """Busco al usuario a partir de su sesión."""
            id = session.get('user')
            if id:
                usuario = obtener_usuario_id(id)
            else:
                usuario = None

            """Si el usuario no existe, lo redirijo al login."""
            if not usuario:
                flash(f'Debe iniciar sesión.', 'danger')
                return redirect(url_for('auth.login'))

            """Verifico si el usuario es system_admin."""
            if usuario.rol.nombre == "System Admin":
                return f(*args, **kwargs)

            """Busco los permisos del usuario."""
            permisos = [permiso.nombre for permiso in usuario.rol.permisos]

            """Verifico si tiene el permiso solicitado."""
            if permiso not in permisos:
                del session["user"]
                """Limpieza de la sesión."""
                session.clear()
                flash("No tienes permisos para acceder a esta página", "danger")
                return redirect(url_for('auth.login'))

            return f(*args, **kwargs)
        return funcion_decorada
    return decorador


def requiere_system_admin(func):
    """Decorador para verificar si el usuario es system admin."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        """Busco al usuario a partir de su sesión."""
        email = session.get('user')
        if email:
            usuario = obtener_usuario_email(email)
        else:
            usuario = None

        """Si el usuario no existe lo redirigo al login."""
        if not usuario:
            flash(f'Debe iniciar sesión.', 'danger')
            return redirect(url_for('auth.login'))
        
        """Si el usuario no es system admin lo redirigo al login."""        
        if usuario.rol.nombre != "System Admin":
            flash(f'No tiene los permisos necesarios para acceder.', 'danger')
            return redirect(url_for('auth.login'))
        return func(*args, **kwargs)
    return wrapper