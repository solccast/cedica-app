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
    return render_template("list_amazonas.html", amazonas=amazonas, show_navbar=True)


@bp_amazonas.get("amazon_create")
def create_amazon():
    """
    Retorna el template para visualizar el form de amazonas y jinetes.
    """
    diagnostics = []
    # Obtengo datos de Selects.
    diagnostics = get_json_data_by("posible-diagnostic.json", "afecciones") #Podría ser Enum
    provinces =  get_json_data_by("localities-and-provinces.json", None)
    kwargs = get_data_for_create_form()
    return render_template("create_amazon.html", **kwargs)

    
@bp_amazonas.get("amazonas")
def amazonas_y_jinetes():
    return render_template("amazon_and_riders.html", show_navbar=True)