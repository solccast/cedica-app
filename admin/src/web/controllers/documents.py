from src.core.amazonas import find_amazona_by_id
from src.core.users.decorators.decorators import tiene_permiso
from src.web.helpers.documentos import documents_form, filter_by, list_documents, get_data_by_document, borrar_documento, check_not_change_doc
from src.core.documentos import filtros_validos, find_document_by_id, delete_document, create_document, is_valid_date_format, obtener_documentos_filtrados, update_document
from flask import Blueprint, render_template, request, redirect, flash, url_for

bp_documents = Blueprint("documentos", __name__, url_prefix="/docs")


@bp_documents.get("/")
@tiene_permiso('ja_index')
def manage_documents():
    """Listar o filtrar amazonas y jinetes."""
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    query_params.pop('page', None)
    docs = None
    nombre = query_params.get('term')
    tipo = query_params.get('tipo')
    orden = query_params.get('orden')
    if not bool(is_valid_date_format(nombre, tipo)):
        flash("Debe elegir uno de los formatos expuestos para buscar por fechas.", "warning")
        return redirect(url_for("documentos.manage_documents"))
    if nombre and tipo:
        if filtros_validos(tipo=tipo, orden=orden):
            docs = filter_by(nombre=nombre, num_page=num_page, tipo=tipo, orden=orden)
            if not docs.items:
                flash("No se encontró ningún documento con dichas características.", "warning")
        else:
            flash("Debe elegir un criterio disponible para el filtrado.", "warning") 
            return redirect(url_for("documentos.manage_documents"))
    else:
        docs = list_documents(num_page=num_page)

    kwargs = documents_form()

    return render_template("documentos/list_documents.html", controlador="documentos.manage_documents", docs=docs, num_page=num_page, query=query_params, **kwargs) 


@bp_documents.get("/crear_documento/<int:amazona_id>")
@tiene_permiso('ja_show')
def manage_documents_by(amazona_id):
    """Lista o filtra documentos asociados a una amazona/jinete."""
    # Extraer parámetros de consulta
    if not find_amazona_by_id(amazona_id):
        flash("No puede buscar documentos por un J/A que no existe", "warning")
        return redirect(url_for('documentos.manage_documents'))
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    query_params.pop('page', None)
    query_params['amazona_id'] = amazona_id
    # Obtener documentos filtrados
    nombre = query_params.get('term')
    tipo = query_params.get('tipo')
    orden = query_params.get('orden')
    # Obtengo todos los docs. en caso de no haber filtrado. (De dicho J/A) 
    if not bool(is_valid_date_format(nombre, tipo)):
        flash("Debe elegir uno de los formatos expuestos para buscar por fechas.", "warning")
        return redirect(url_for("documentos.manage_documents_by",amazona_id=amazona_id))
    docs = obtener_documentos_filtrados(term="", tipo="", orden=orden, num_page=num_page, amazona_id=amazona_id)
    if nombre and tipo:
        if not filtros_validos(tipo=tipo, orden=orden):
            flash("Debe elegir un criterio disponible para el filtrado.", "warning")
        else:
            docs = obtener_documentos_filtrados(term=nombre, tipo=tipo, orden=orden, num_page=num_page, amazona_id=amazona_id)
            if not docs.items:
                flash("No se encontró ningún documento con dichas características.", "warning")
    # Preparar datos adicionales para la plantilla
    kwargs = documents_form(amazona_id)
    return render_template(
        "documentos/list_documents.html",
        controlador="documentos.manage_documents_by",
        query=query_params,
        docs=docs,
        num_page=num_page,
        **kwargs
    )


@bp_documents.get("/formulario_documento/<int:amazona_id>")
@tiene_permiso('ja_create')
def crear_documento(amazona_id):
    """Retorna el template para visualizar el form de documentos."""
    kwargs = documents_form(amazona_id)
    return render_template("documentos/create_document.html", **kwargs)


@bp_documents.get("/crear_link/<int:amazona_id>")
@tiene_permiso('ja_create')
def crear_link(amazona_id):
    """Retorna el template para visualizar el form de documentos."""
    kwargs = documents_form(amazona_id)
    return render_template("documentos/create_link.html", **kwargs)


@bp_documents.post("/crear_documento")
@tiene_permiso('ja_create')
def generar_documento():
    """Procesa el formulario para crear un nuevo documento."""
    amazona_id = request.form.get("amazona_id")
    if not amazona_id:
        flash("Debe seleccionar una amazona para lograr generar un documento.", "warning")
        return redirect(url_for("documentos.manage_documents"))
    kwargs = None
    try:
        # Validar datos y obtener kwargs
        kwargs = get_data_by_document(amazon_id=amazona_id)
        
        # Intentar crear el documento
        create_document(**kwargs)
        flash("Documento creado con éxito.", "success")
    
    except ValueError as e:
        # Manejar errores de validación
        flash(str(e), "warning")
        return redirect(url_for("documentos.crear_documento", amazona_id=amazona_id))
    
    except Exception as e:
        # Manejar errores generales
        route = "documentos.crear_link" if kwargs.get('es_enlace') else "documentos.crear_documento"
        flash("Ocurrió un error al crear el documento.", "warning")
        return redirect(url_for(route, amazona_id=amazona_id))
    
    return redirect(url_for("documentos.manage_documents_by", amazona_id=amazona_id))


@bp_documents.get("/editar/<int:id>")
@tiene_permiso('ja_update')
def mostrar_editar_documento(id):
    document = find_document_by_id(id)
    kwargs = documents_form(document.amazona_id)
    template = 'documentos/create_link.html' if document.es_enlace else 'documentos/create_document.html'
    return render_template(template, doc=document, **kwargs)


@bp_documents.post("/editar/<int:id>")
@tiene_permiso('ja_update')
def editar_documento(id):
    """Procesa el formulario para editar un documento existente."""
    document = find_document_by_id(id)
    if not document.amazona_id:
        flash("Error eliminando doc asociado a J/A.", "warning")
        return redirect(url_for("documentos.manage_documents"))
    if not document:
        flash("Documento no encontrado.", "warning")
        return redirect(url_for("documentos.manage_documents"))
    try:
        if check_not_change_doc(document, id) is not None:
            flash("Documento actualizado con éxito.", "success")
            return redirect(url_for("documentos.manage_documents_by", amazona_id=document.amazona_id))
        kwargs = get_data_by_document(amazon_id=document.amazona_id)
        # Lógica para reescribir el documento si se sube uno nuevo
        if request.files.get("file"):
            borrar_documento(document.path_to_doc)  # Borrar el anterior si es necesario
        kwargs["id"] = document.id
        update_document(**kwargs)
        flash("Documento actualizado con éxito.", "success")
    except ValueError as e:
        flash(str(e), "warning")
        return redirect(url_for("documentos.editar_documento", id=id))
    except Exception as e:
        flash(f"Error al actualizar el documento", "warning")
        return redirect(url_for("documentos.editar_documento", id=id))
    return redirect(url_for("documentos.manage_documents_by", amazona_id=document.amazona_id))

 
@bp_documents.get("/eliminar/<int:id>")
@tiene_permiso('ja_destroy')
def eliminar_documentos(id):
    """Elimino Documento asociado a Amazonas: en MinIO y BD"""
    document = find_document_by_id(id)
    if (document):
        if not document.es_enlace:
            borrar_documento(document.path_to_doc)
        delete_document(document)
    elif not document:
        flash("El documento no existe en el sistema, se redirige al listado de documentos.", "success")
        return redirect(url_for('documentos.manage_documents'))
    flash("Documento eliminado correctamente.", "success")
    return redirect(url_for('documentos.manage_documents_by', amazona_id=document.amazona_id))