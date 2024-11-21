from src.core.users.decorators.decorators import tiene_permiso
from flask import Blueprint, render_template, session
from src.web.helpers.statistics import amazon_data, get_data, check_perms
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin

bp_stats = Blueprint("stats", __name__, url_prefix="/data-stats")


@bp_stats.get("/")
@tiene_permiso('ja_show')
def get_stats():
    """ Retorna el template del módulo de estadísticas y el conjunto de datos"""
    email = session.get("user")
    permisos = obtener_permisos_usuario(email)
    system_admin = es_system_admin(email)
    stats = get_data()
    kwargs = amazon_data()
    return render_template("statistics/stats.html",
                           permisos=permisos, 
                           system_admin=system_admin,
                           datos = stats, data=kwargs)