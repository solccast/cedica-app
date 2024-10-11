from src.web.helpers.amazonas_handler import list_and_filters, validar_filtros, filter_by, create_amazon as get_create_form
from src.web.helpers.amazonas_handler import list_amazons as get_amazons
from flask import Blueprint, render_template, request, redirect, flash, url_for
from src.core.models import amazonas as amazons

bp_amazonas = Blueprint("amazonas", __name__, url_prefix="/amazonas")


@bp_amazonas.get("index/<int:num_page>")
def list_amazonas(num_page=1):
    #Retorna el template para listar amazonas y jinetes.
    amazonas_data = get_amazons(num_page=num_page)
    return render_template("list_amazonas.html",
                            amazonas=amazonas_data["amazonas"],
                            data=amazonas_data["seeker_filters"])


@bp_amazonas.get("index/<int:num_page>")
def filter_amazonas(num_page=1):
    """Genera el filtrado de amazonas y jinetes."""
    
    nombre = request.form.get("nombre")
    tipo = request.form.get("tipo")
    orden = request.form.get("orden")
    select_filters = list_and_filters()
    try:
        if validar_filtros(nombre, tipo, orden):
            amazonas = filter_by(nombre=nombre, tipo=tipo, orden=orden)
        else:
            flash("Vuelva a seleccionar los filtros, debe elegir criterio e ingresar algún caracter")
            return redirect(url_for("amazonas.list_amazonas", num_page=num_page))            
    except ValueError:
        print("Ha ocurrido un error intentando filtrar los valores!")
        return redirect(url_for("amazonas.list_amazonas", num_page=num_page))
    if amazonas.items == []:
        flash("No se encontró ningún jinete/amazonas con dichas características.")
        return redirect(url_for("amazonas.list_amazonas", num_page=num_page))            
    return render_template("list_amazonas.html", amazonas=amazonas, data=select_filters, num_page=num_page)


@bp_amazonas.get("amazon_create")
def create_amazon():
    """
    Retorna el template para visualizar el form de amazonas y jinetes.
    """
    kwargs = get_create_form()
    return render_template("create_amazon.html", **kwargs)

    
@bp_amazonas.get("amazonas")
def amazonas_y_jinetes():
    return render_template("amazon_and_riders.html")