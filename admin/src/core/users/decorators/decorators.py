from functools import wraps
from flask import request, redirect, url_for, flash, session
from src.core.users.models.usuario import Usuario
from src.web.controllers.auth import bp_auth

"""Decorador para verificar si el usuario cumple con los permisos."""
def tiene_permiso(permiso):
    def decorador(f):
        @wraps(f)
        def funcion_decorada(*args, **kwargs):
            """Busco al usuario a partir de su sesión."""
            email = session.get('user')
            if email:
                usuario = Usuario.query.filter_by(email=email).first()
            else:
                usuario = None

            """Si el usuario no existe lo redirigo al login."""
            if not usuario:
                return redirect(url_for('auth.login'))

            """Busco los permisos del usuario."""
            permisos = [permiso.nombre for permiso in usuario.rol.permisos]

            """Verifico si tiene el permiso solicitado."""
            if permiso not in permisos:
                return redirect(url_for('auth.login'))
            return f(*args, **kwargs)
        return funcion_decorada
    return decorador

"""Decorador para verificar si el usuario es system admin."""
def requiere_system_admin(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        """Busco al usuario a partir de su sesión."""
        email = session.get('user')
        if email:
            usuario = Usuario.query.filter_by(email=email).first()
        else:
            usuario = None

        """Si el usuario no existe lo redirigo al login."""
        if not usuario:
            return redirect(url_for('auth.login'))
        
        """Si el usuario no es system admin lo redirigo al login."""        
        if usuario and not usuario.system_admin:
            return redirect(url_for('auth.login'))
        return func(*args, **kwargs)
    return wrapper