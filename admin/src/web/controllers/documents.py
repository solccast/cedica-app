from src.core.models.amazonas import find_amazona_by_id
from src.web.helpers.documentos import borrar_documento, documents_form, download_document, filter_by, filtros_validos, list_documents, get_data_by_document, valid_data, validate_extension
from src.core.models.documentos import find_documents_by_amazon, find_document_by_id, delete_document, create_document, find_documents_by_amazon, update_document
from flask import Blueprint, render_template, request, redirect, flash, url_for

bp_documents = Blueprint("documentos", __name__, url_prefix="/docs")

@bp_documents.get("/")
def manage_documents():
    """Listar o filtrar documentos."""
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    query_params.pop('page', None)
    title = query_params.get('term')
    tipo = query_params.get('tipo')
    orden = query_params.get('orden')
    docs = list_documents(num_page=num_page)
    try:
        if title and filtros_validos(tipo, orden):
            docs = filter_by(nombre=title, tipo=tipo, num_page=num_page, per_page=5, orden=orden)
            if not docs:
                docs = list_documents(num_page=num_page)
                flash("No se encontró ningún Documento con dichas características.")
    except ValueError:
        flash("Para el ordenamiento deben ingresarse valores válidos")
    data = documents_form()

    return render_template(
        "documentos/list_documents.html",
        controlador="documentos.manage_documents",
        query=query_params,
        docs=docs,
        data=data,
        num_page=num_page)


@bp_documents.get("/amazona/<int:amazona_id>")
def manage_documents_by(amazona_id):
    """Listar o filtrar documentos de una amazona/jinete específico."""
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    query_params.pop('page', None)
    query_params['amazona_id'] = amazona_id
    # Busca documentos asociados a la amazona
    docs = find_documents_by_amazon(amazona_id, num_page=num_page)
    if not docs:
        flash("No posee asociados documentos dicha amazona.")
    
    data = documents_form()
    return render_template(
    "documentos/list_documents.html",
    controlador="documentos.manage_documents_by",
    amazona_id=amazona_id,  # Esto asegura que el ID esté disponible en la plantilla
    query=query_params,
    docs=docs,
    data=data,
    num_page=num_page)


@bp_documents.get("/crear_documento/<int:amazona_id>")
def crear_documento(amazona_id):
    """Mostrar formulario para crear un nuevo documento."""
    kwargs = documents_form(amazona_id)
    return render_template("documentos/create_document.html", **kwargs)


@bp_documents.post("/crear_documento")
def generar_documento():
    """Procesa el formulario para crear un nuevo documento."""
    amazona_id = request.form.get("amazona_id")
    if not amazona_id:
        flash("Error: No se encontró el ID de la amazona.")
        return redirect(url_for("documentos.crear_documento", amazona_id=amazona_id))

    kwargs = get_data_by_document()
    if not valid_data(kwargs, request.files.get("file")):
        flash("Todos los campos son requeridos.")
        return redirect(url_for("documentos.crear_documento", amazona_id=amazona_id))
    try:
        create_document(**kwargs)
        flash("Documento creado con éxito.")
    except Exception as e:
        flash(f"Error al crear el documento: {str(e)}")
        return redirect(url_for("documentos.crear_documento", amazona_id=amazona_id))
    
    return redirect(url_for("documentos.manage_documents_by", amazona_id=amazona_id))




@bp_documents.get("/editar/<int:id>")
def mostrar_editar_documento(id):
    document = find_document_by_id(id)
    kwargs = documents_form(document.amazona_id) 
    return render_template("documentos/create_document.html", doc=document, **kwargs)

@bp_documents.post("/editar/<int:id>")
def editar_documento(id):
    """Procesa el formulario para editar un documento existente."""
    document = find_document_by_id(id)
    if not document:
        flash("Documento no encontrado.")
        return redirect(url_for("documentos.manage_documents_by", amazona_id=document.amazona_id))
    
    kwargs = get_data_by_document()
    if not valid_data(kwargs, request.files.get("file")):
        flash("Todos los campos son requeridos.")
        return redirect(url_for("documentos.editar_documento", id=id))

    try:
        # Lógica para reescribir el documento si se sube uno nuevo
        if request.files.get("file"):
            borrar_documento(document.path_to_doc)  # Borrar el anterior si es necesario
        kwargs["id"] = document.id
        update_document(**kwargs)
        flash("Documento actualizado con éxito.")
    except Exception as e:
        flash(f"Error al actualizar el documento: {str(e)}")
        return redirect(url_for("documentos.editar_documento", id=id))
    
    return redirect(url_for("documentos.manage_documents_by", amazona_id=document.amazona_id))



@bp_documents.post("/editar/<int:id>")
def actualizar(id):
    document = get_data_by_document()
    update_document(**document)
    flash("Documento editado correctamente")
    return redirect(url_for("documentos.manage_documents_by",amazona_id=document["amazona_id"]))


@bp_documents.get("/eliminar/<int:id>")
def eliminar_documentos(id):
    document = find_document_by_id(id)
    try:
        borrar_documento(document.path_to_doc)
        delete_document(id)
    except Exception:
        flash("El documento no pudo ser eliminado", "error")
    flash("Documento eliminado correctamente", "success")
    return redirect(url_for('documentos.manage_documents_by', amazona_id=document.amazona_id))


@bp_documents.get("/descargar/<int:id>")
def descargar_documento(id):
    return download_document(id)
