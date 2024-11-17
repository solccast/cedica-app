from flask import Blueprint, render_template, request, url_for, redirect, flash, session, jsonify
from src.core.users.services import services
from src.core.users.validations import validations
from src.core.oauth import oauth

bp_auth = Blueprint("auth", __name__, url_prefix="/acceso")

@bp_auth.get("/")
def login():
    """Retorna el HTML correspondiente para el formulario de inicio de sesión."""

    return render_template("auth/login.html")


@bp_auth.get('/login-google')
def login_with_google():
    redirect_uri = url_for('auth.login_with_google_callback', _external=True)
    return oauth.google.authorize_redirect(redirect_uri) 


@bp_auth.get('/login-google/callback')
def login_with_google_callback():
    """
    Callback para el inicio de sesión con Google. Evalúa el email del usuario que inició sesión y
    registra el acceso si el usuario existe o si el usuario no está bloqueado.
    """
    token = oauth.google.authorize_access_token()
    user_info = token['userinfo']
    user = services.obtener_usuario_email(user_info["email"])

    if not user:
        validations.validar_registrar_usuario_google(user_info)
        services.registrar_usuario_google(user_info)
        flash("Tu cuenta quedó pendiente de validación.", "success")
        return redirect(url_for("auth.login"))

    if not services.usuario_aprobado(user):
        flash("Tu cuenta aún no ha sido aprobada.", "danger")
        return redirect(url_for("auth.login"))
    
    if services.usuario_esta_bloqueado(user):
        flash("Usuario bloqueado, contáctese con el administrador", "danger")
        return redirect(url_for("auth.login"))

    session["user"] = user_info["email"]
    flash("Bienvenido, la sesión se inició correctamente", "success")
    permisos = services.obtener_permisos_usuario(session.get("user"))
    system_admin = services.es_system_admin(session.get("user"))

    return render_template('home.html', permisos=permisos, system_admin=system_admin)


@bp_auth.post("/")
def authenticate():
    """
    Valida los datos recibidos para confirmar el acceso al sitio o no.
    """
    params = request.form
    user = services.obtener_usuario_email(params["email"])

    if not user :
        flash("Usuario no registrado en el sistema", "danger")
        return redirect(url_for("auth.login"))

    if services.validar_contraseña(user, params["password"]) is None:
        flash("Usuario o contraseña incorrecta", "danger")
        return redirect(url_for("auth.login"))

    if services.usuario_esta_bloqueado(user):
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