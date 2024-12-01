from src.core.users.decorators.decorators import tiene_permiso
from flask import Blueprint, render_template
from src.web.helpers.statistics import amazon_data, get_data, check_perms

bp_stats = Blueprint("stats", __name__, url_prefix="/data-stats")


@bp_stats.get("/")
@tiene_permiso('ja_show')
def get_stats():
    """ Retorna el template del módulo de estadísticas y el conjunto de datos"""
    stats = get_data()
    kwargs = amazon_data()
    return render_template("statistics/stats.html",
                           datos = stats, data=kwargs)