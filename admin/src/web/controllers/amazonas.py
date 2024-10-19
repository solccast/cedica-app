from src.core.users.decorators.decorators import tiene_permiso
from src.web.helpers.amazonas import gestionar_permisos, list_and_filters, filtros_validos, filter_by, amazon_form as get_create_form
from src.web.helpers.amazonas import validate_fields, list_amazons as get_amazons, get_data_by_amazona
from flask import Blueprint, render_template, request, redirect, flash, url_for, session
from src.core.amazonas import amazonas, delete_amazona, find_amazona_by_id, update_amazona
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin

bp_amazonas = Blueprint("amazonas", __name__, url_prefix="/amazonas")


@bp_amazonas.get("/")
def modulo_amazonas():
    """
    Retorna el template del modulo de amazonas
    """
    email = session.get("user")
    permisos = obtener_permisos_usuario(email)
    system_admin = es_system_admin(email)
    return render_template("amazonas/amazon_and_riders.html", permisos=permisos, system_admin=system_admin)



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

    amazonas = get_amazons(num_page=num_page)  # Cargar todos si los filtros no son válidos
    try:
        if nombre or tipo:  # Solo validar si hay un nombre o tipo
            if filtros_validos(nombre, tipo, orden):
                amazonas = filter_by(nombre=nombre, tipo=tipo, num_page=num_page, per_page=5, orden=orden)
                if not amazonas.items:
                    flash("No se encontró ningún jinete/amazona con dichas características.")
            else:
                flash("Debe elegir un criterio disponible para el filtrado.")        
    except ValueError:
        print("Ha ocurrido un error intentando filtrar los valores!")
        amazonas = get_amazons(num_page=num_page)  # Cargar todos en caso de error

    kwargs = gestionar_permisos()
    select_filters = list_and_filters()
    return render_template("amazonas/list_amazonas.html",
                           controlador="amazonas.manage_amazonas",
                            query=query_params, amazonas=amazonas,
                            data=select_filters, num_page=num_page,
                            **kwargs)


@bp_amazonas.get("amazon_create")
@tiene_permiso('ja_create')
def create_amazon():
    """Retorna el template para visualizar el form de amazonas y jinetes."""
    kwargs = get_create_form()
    # Obtener permisos y agregarlos al diccionario que se desglosa en par/valor al template
    kwargs.update(gestionar_permisos())
    return render_template("amazonas/create_amazon.html", **kwargs)

    
    
@bp_amazonas.post("amazon_create")
@tiene_permiso('ja_create')
def create_new_amazon():
    """Crea amazona y jinetes."""
    amazona = get_data_by_amazona()
    try:
        # Validar y Guardar en la base de datos
        validate_fields(amazona=amazona)
        amazonas.create_amazona(**amazona)
        flash('Amazona/Jinete creada/o exitosamente!', 'success')
    except Exception as e:
        flash('Error al crear la amazona: {}'.format(str(e)), 'error')
        return redirect(url_for('amazonas.create_new_amazon'))
    return redirect(url_for('amazonas.manage_amazonas'))  
    

    
@bp_amazonas.get("/editar/<int:id>")
@tiene_permiso('ja_show')
def editar_amazona(id):
    amazona = find_amazona_by_id(id)
    kwargs = get_create_form()
    kwargs.update(gestionar_permisos())
    return render_template("amazonas/create_amazon.html", amazona=amazona, **kwargs)


@bp_amazonas.post("/editar/<int:id>")
@tiene_permiso('ja_update')
def editar(id):
    amazona = get_data_by_amazona()
    update_amazona(**amazona)
    flash("Amazona editada correctamente")
    return redirect(url_for("amazonas.manage_amazonas"))


@bp_amazonas.get("/eliminar/<int:id>")
@tiene_permiso('ja_destroy')
def eliminar_amazonas(id):
    delete_amazona(id)
    flash("Amazona/Jinete eliminado correctamente", "success")
    return redirect(url_for('amazonas.manage_amazonas'))