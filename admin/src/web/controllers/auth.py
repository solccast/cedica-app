from flask import Blueprint, render_template, request

bp_auth = Blueprint("auth", __name__, url_prefix="/acceso")

@bp_auth.route("/", methods=["GET"])
def log_in():
    """
    Retorna el HTML correspondiente para el formulario de inicio de sesión.
    """

    return render_template("login.html")


@bp_auth.route("/", methods=["POST"])
def access():
    """
    Valida los datos recibidos para confirmar el acceso al sitio o no.

    """
    print("Estamos acá se recibio:", request.form.get("email"), request.form.get("password"))
    return f"Hola :/ {request.form}"


def log_out():
    """
    Cierra sesión de un usuario.
    """
    pass