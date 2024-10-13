from src.web.helpers.amazonas_handler import list_and_filters, filtros_validos, filter_by, amazon_form as get_create_form
from src.web.helpers.amazonas_handler import list_amazons as get_amazons, get_data_by_amazona
from flask import Blueprint, render_template, request, redirect, flash, url_for
from src.core.models import amazonas as amazons

bp_amazonas = Blueprint("amazonas", __name__, url_prefix="/amazonas")


@bp_amazonas.get("/")
def modulo_amazonas():
    """
    Retorna el template del modulo de amazonas
    """
    return render_template("amazon_and_riders.html")



@bp_amazonas.get("index/")
def manage_amazonas():
    """Listar o filtrar amazonas y jinetes."""
    
    # Obtener parámetros de búsqueda
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    query_params.pop('page', None)
    nombre = query_params.get('term')
    tipo = query_params.get('tipo')
    orden = query_params.get('orden')
    try:
        if nombre or tipo:  # Solo validar si hay un nombre o tipo
            if filtros_validos(nombre, tipo, orden):
                amazonas = filter_by(nombre=nombre, tipo=tipo, num_page=num_page, per_page=5, orden=orden)
                if not amazonas.items:
                    flash("No se encontró ningún jinete/amazona con dichas características.")
            else:
                flash("Debe elegir un criterio disponible para el filtrado.")
                amazonas = get_amazons(num_page=num_page)  # Cargar todos si los filtros no son válidos
        else:
            # Si no hay parámetros, cargar todos los amazonas
            amazonas = get_amazons(num_page=num_page)
        
    except ValueError:
        print("Ha ocurrido un error intentando filtrar los valores!")
        amazonas = get_amazons(num_page=num_page)  # Cargar todos en caso de error


    select_filters = list_and_filters()

    return render_template("list_amazonas.html",controlador="amazonas.manage_amazonas", query=query_params, amazonas=amazonas, data=select_filters, num_page=num_page)


@bp_amazonas.get("amazon_create")
def create_amazon():
    """Retorna el template para visualizar el form de amazonas y jinetes."""
    kwargs = get_create_form()
    return render_template("create_amazon.html", **kwargs)

    
    
@bp_amazonas.post("amazon_create")
def create_new_amazon():
    """
    Crea amazona y jinetes.
    """
    # Validación básica (puedes personalizarla más)
    amazona = get_data_by_amazona()
    try:
        # Guardar en la base de datos
        amazons.create_amazona(**amazona)
        flash('Amazona/Jinete creada/o exitosamente!', 'success')
    except Exception as e:
        flash('Error al crear la amazona: {}'.format(str(e)), 'error')
        return redirect(url_for('amazonas.create_new_amazon'))
    return redirect(url_for('amazonas.manage_amazonas'))  
    

    
@bp_amazonas.get("/editar/<int:id>")
def editar_amazona(id):
    amazona = amazons.find_amazona_by_id(id)
    kwargs = get_create_form()
    return render_template("create_amazon.html", amazona=amazona, **kwargs)


@bp_amazonas.post("/editar/<int:id>")
def editar(id):
    amazona = get_data_by_amazona()
    amazona['id'] = id  
    amazons.update_amazona(**amazona)
    flash("Amazona editada correctamente")
    return redirect(url_for("amazonas.manage_amazonas"))


@bp_amazonas.get("/eliminar/<int:id>")
def eliminar_amazonas(id):
    amazons.delete_amazona(id)
    flash("Amazona/Jinete eliminado correctamente", "success")
    return redirect(url_for('amazonas.manage_amazonas'))
