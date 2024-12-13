from src.core.amazonas.services.amazonas_services import ValidationError, validate_fields_in_amazon_form
from src.core.users.decorators.decorators import tiene_permiso
from src.web.helpers.amazonas import list_and_filters, filtros_validos, get_data_by_amazona, filter_by, amazon_form as get_create_form
from flask import Blueprint, render_template, request, redirect, flash, url_for
from src.core.amazonas import create_amazona, delete_amazona, exist_amazona_by_id, find_amazona_by_id, update_amazona, list_amazonas as get_amazons

bp_amazonas = Blueprint("amazonas", __name__, url_prefix="/amazonas")


@bp_amazonas.get("/")
@tiene_permiso('ja_index')
def modulo_amazonas():
    """Retorna el template del modulo de amazonas"""
    return render_template("amazonas/amazon_and_riders.html")


@bp_amazonas.get("index/")
@tiene_permiso('ja_index')
def manage_amazonas():
    """Listar o filtrar amazonas y jinetes."""
    
    # Obtener parámetros de búsqueda
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)

    query_params.pop('page', None)
    nombre = query_params.get('term')
    tipo = query_params.get('tipo')
    orden = query_params.get('orden')

    amazonas = get_amazons(num_page=num_page)
    try:
        if nombre or tipo:
            if filtros_validos(nombre, tipo, orden):
                amazonas = filter_by(nombre=nombre, tipo=tipo, num_page=num_page, orden=orden)
                if not amazonas.items:
                    flash("No se encontró ningún jinete/amazona con dichas características.")
            else:
                flash("Debe elegir un criterio disponible para el filtrado.")        
    except ValueError:
        flash("Debe elegir valores válidos para el filtrado.")        
        amazonas = get_amazons(num_page=num_page)

    kwargs = list_and_filters()
    return render_template("amazonas/list_amazonas.html",
                            controlador="amazonas.manage_amazonas",
                            query=query_params, amazonas=amazonas,
                            num_page=num_page, **kwargs)


@bp_amazonas.get("amazon_create")
@tiene_permiso('ja_create')
def create_amazon():
    """Retorna el template para visualizar el form de amazonas y jinetes."""
    kwargs = get_create_form()
    return render_template("amazonas/create_amazon.html", **kwargs)

    
@bp_amazonas.post("amazon_create")
@tiene_permiso('ja_create')

def create_new_amazon():
    """Crea un nuevo amazona/jinete."""
    amazona = get_data_by_amazona()
    try:
        validate_fields_in_amazon_form(amazona)
        create_amazona(**amazona)
        flash("Amazona/Jinete creado exitosamente.", "success")
    except ValidationError as ve:
        flash(str(ve), "warning")
        return redirect(url_for("amazonas.create_new_amazon"))
    except Exception as e:
        flash("Ocurrió un error inesperado al crear el Amazona.", "warning")
        return redirect(url_for("amazonas.create_new_amazon"))
    return redirect(url_for("amazonas.manage_amazonas"))
    
@bp_amazonas.get("/editar/<int:id>")
@tiene_permiso('ja_show')
def editar_amazona(id):
    amazona = find_amazona_by_id(id)
    if not amazona:
        flash("Dicho J/A elegido no existe", "warning")
        return redirect(url_for("amazonas.manage_amazonas"))
    kwargs = get_create_form()
    return render_template("amazonas/create_amazon.html", amazona=amazona, **kwargs, locality=amazona.localidad_actual)


@bp_amazonas.post("/editar/<int:id>")
@tiene_permiso('ja_update')
def editar(id):
    amazona = exist_amazona_by_id(id)
    if not amazona:
        flash("El Amazona/Jinete seleccionado no existe.", "warning")
        return redirect(url_for("amazonas.manage_amazonas"))

    try:
        amazona = get_data_by_amazona()
        validate_fields_in_amazon_form(amazona, edit=True)
        amazona['id'] = id
        update_amazona(**amazona)
        flash("Amazona editada correctamente.", "success")
    except ValidationError as ve:
        flash(str(ve), "warning")
        return redirect(url_for("amazonas.editar_amazona", id=id))
    except Exception as e:
        flash("Ocurrió un error inesperado al editar el Amazona (Considere que el DNI no debe repetirse).", "warning")
        return redirect(url_for("amazonas.manage_amazonas"))
    return redirect(url_for("amazonas.manage_amazonas"))


@bp_amazonas.post("/eliminar/<int:id>")
@tiene_permiso('ja_destroy')
def eliminar_amazonas(id):
    amazona = find_amazona_by_id(id)
    if not amazona:
        flash("Dicho J/A elegido no existe", "warning")
    else:    
        delete_amazona(amazona)
        flash("Amazona/Jinete eliminado correctamente con id " + str(id), "success")
    return redirect(url_for('amazonas.manage_amazonas'))