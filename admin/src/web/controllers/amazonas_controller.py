from src.web.helpers.utils.file_handler import get_json_data_by
from src.web.helpers.amazonas_handler import create_amazon as get_data_for_create_form
from flask import Blueprint, render_template
from src.core.models import amazonas as amazons
bp_amazonas = Blueprint("amazonas", __name__, url_prefix="/amazonas")

@bp_amazonas.get("index/<int:num_page>")
def list_amazonas(num_page=1):
    """
    Retorna el template para listar amazonas y jinetes.
    """
    amazonas = amazons.list_amazonas(num_page=num_page, per_page=5)
    return render_template("list_amazonas.html", amazonas=amazonas)


@bp_amazonas.get("amazon_create")
def create_amazon():
    """
    Retorna el template para visualizar el form de amazonas y jinetes.
    """
    kwargs = get_data_for_create_form()
    return render_template("create_amazon.html", **kwargs)

    
@bp_amazonas.post("amazon_creaaaste")
def createa_amazon():
    """
    Retorna el template para visualizar el form de amazonas y jinetes.
    """
    kwargs = get_data_for_create_form()
    return render_template("create_amazon.html", **kwargs)
    
    
@bp_amazonas.get("amazonas")
def amazonas_y_jinetes():
    return render_template("amazon_and_riders.html")