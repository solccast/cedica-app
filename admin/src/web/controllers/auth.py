from flask import Blueprint, render_template, request, url_for, redirect, flash, session
from src.core import auth


bp_auth = Blueprint("auth", __name__, url_prefix="/acceso")

@bp_auth.get("/")
def login():
    """
    Retorna el HTML correspondiente para el formulario de inicio de sesión.
    """

    return render_template("auth/login.html")


@bp_auth.post("/")
def authenticate():
    """
    Valida los datos recibidos para confirmar el acceso al sitio o no.

    """
    params = request.form #se obtenemos los parametros en cada request
    
    user = auth.check_user(params["email"], params["password"])

    if not user:
        flash("Usuario o contraseña incorrecta", "error")
        print("Usuario o contraseña incorrecta")
        return redirect(url_for("auth.login"))

    session["user"] = user.email
    flash("Bienvenido, la sesión se inició correctamente", "success")    
    print("Bienvenido, la sesión se inició correctamente")    
    #return redirect(url_for("usuarios.inicio"))
    return "genial, pudiste entrar xd"


def logout():
    """
    Cierra sesión de un usuario.
    """
    if session.get("user"):
        del session["user"] #borramos la sesion
        session.clear() #limpiamos la sesion
        print("session cerrada")
        flash("Sesión cerrada correctamente", "info")
    else:
        flash("No hay sesión activa", "error")

    return redirect(url_for("auth.login")) #redirigimos al login
