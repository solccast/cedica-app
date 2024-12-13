from functools import wraps
from flask import redirect, url_for, session, flash
from src.core.users.services.services import chequeo_system_admin, chequeo_permiso, obtener_usuario_id

def tiene_permiso(permiso):
    """Decorador para verificar si el usuario cumple con los permisos o es system_admin."""
    def decorador(f):
        @wraps(f)
        def funcion_decorada(*args, **kwargs):
            """Busco al usuario a partir de su sesión."""
            id = session.get('user')

            if not id:
                flash("Requiere iniciar sesión para acceder a esta página", "danger")
                return redirect(url_for('auth.login'))

            usuario = obtener_usuario_id(id)

            """Verifico si el usuario es system_admin o tiene el permiso."""
            if chequeo_system_admin(usuario) or chequeo_permiso(usuario, permiso):
                return f(*args, **kwargs)

            """Si no tiene el permiso lo redirige al home."""
            flash("No tienes permisos para acceder a la sección solicitada", "danger")
            return redirect(url_for('home'))

        return funcion_decorada
    return decorador


def requiere_system_admin(func):
    """Decorador para verificar si el usuario es system admin."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        
        """Busco al usuario a partir de su sesión."""
        id = session.get('user')

        if not id:
            flash("Require iniciar sesión para acceder a esta página", "danger")
            return redirect(url_for('auth.login'))
        
        usuario = obtener_usuario_id(id)

        """Si el usuario no existe o no es system admin lo redirigo al login."""
        if not chequeo_system_admin(usuario):
            flash(f'No tiene los permisos necesarios para acceder.', 'danger')
            return redirect(url_for('home'))
        
        return func(*args, **kwargs)
    return wrapper