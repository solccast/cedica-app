from functools import wraps
from flask import request, redirect, url_for, flash, session
from src.core.users.models.usuario import Usuario
from src.core.auth import find_user_by_email

def tiene_permiso(permiso):
    def decorador(f):
        @wraps(f)
        def funcion_decorada(*args, **kwargs):
            email = session.get('user')
            usuario = find_user_by_email(email) if email else None  # Busca el usuario por email

            if not usuario:
                flash("Usuario no encontrado.", "danger")
                return redirect(url_for('login'))  # O a donde desees redirigir

            # Obtener los permisos del rol del usuario
            permisos_usuario = [permiso.nombre for permiso in usuario.rol.permisos]

            if permiso not in permisos_usuario:
                flash("No tienes permiso para realizar esta acción.", "danger")
                return redirect(url_for('usuarios.index'))  # Cambia 'usuarios.index' por tu ruta deseada
            return f(*args, **kwargs)
        return funcion_decorada
    return decorador
