from flask import Blueprint, render_template, request, url_for, redirect, flash, session
from src.core.users.services import services

bp_auth = Blueprint("auth", __name__, url_prefix="/acceso")

@bp_auth.get("/")
def login():
    """Retorna el HTML correspondiente para el formulario de inicio de sesión."""

    return render_template("auth/login.html")


@bp_auth.post("/")
def authenticate():
    """Valida los datos recibidos para confirmar el acceso al sitio o no."""

    params = request.form
    
    user = services.validar_contraseña(params["email"], params["password"])

    if user is None:
        flash("Usuario o contraseña incorrecta", "danger")
        return redirect(url_for("auth.login"))

    if services.usuario_esta_bloqueado(user.email):
        flash("Usuario bloqueado, contacte con el administrador", "danger")
        return redirect(url_for("auth.login"))
        
    """Almacenamiento de la sesión del usuario."""
    session["user"] = user.email
    flash("Bienvenido, la sesión se inició correctamente", "success")

    """Renderización del HTML."""
    permisos = services.obtener_permisos_usuario(session.get("user"))
    system_admin = services.es_system_admin(session.get("user"))
    return render_template('home.html', permisos=permisos, system_admin=system_admin)


@bp_auth.get("/salir")
def logout():
    """Cierre de sesión de un usuario."""

    if session.get("user"):
        """Borrado de la sesión."""
        del session["user"]
        """Limpieza de la sesión."""
        session.clear()
        flash("Sesión cerrada correctamente", "info")
    else:
        flash("No hay sesión activa", "danger")

    """Redirección al login."""
    return redirect(url_for("home"))