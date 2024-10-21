from src.web.helpers.amazonas import gestionar_permisos
from src.core.users.decorators.decorators import tiene_permiso
from src.core.amazonas import find_amazona_by_id
from src.web.helpers.documentos import documents_form, list_documents, get_data_by_document, valid_data, borrar_documento, download_document
from src.core.documentos import find_documents_by_amazon, find_document_by_id, delete_document, create_document, find_documents_by_amazon, update_document
from flask import Blueprint, render_template, request, redirect, flash, url_for

bp_documents = Blueprint("documentos", __name__, url_prefix="/docs")


@bp_documents.get("/")
@tiene_permiso('ja_index')
def manage_documents():
    """Listar o filtrar amazonas y jinetes."""
    
    # Obtener parámetros de búsqueda
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    docs = list_documents(num_page=num_page)
    kwargs = documents_form()
    kwargs.update(gestionar_permisos())
    return render_template("documentos/list_documents.html",
                            controlador="documentos.manage_documents",
                            docs=docs, num_page=num_page,
                            query_params=query_params, **kwargs) 


@bp_documents.get("/crear_documento/<int:amazona_id>")
@tiene_permiso('ja_show')
def manage_documents_by(amazona_id):
    """Listar o filtrar amazonas y jinetes."""
    
    # Obtener parámetros de búsqueda
    query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)
    query_params.pop('page', None)
    query_params['amazona_id'] = amazona_id
    # Busca documentos asociados a la amazona
    docs = find_documents_by_amazon(amazona_id, num_page=num_page)
    if not docs:
        flash("No posee asociados documentos dicha amazona.")
    kwargs = gestionar_permisos()
    kwargs.update(documents_form(amazona_id))
    return render_template("documentos/list_documents.html",
                            controlador="documentos.manage_documents_by",
                            query_params=query_params, docs=docs,
                            num_page=num_page, **kwargs)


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
        flash(f"Error al crear el documento, algún valor no es válido")
        redirect_controller = "documentos.crear_documento" if not kwargs["es_enlace"] else "documentos.crear_link"

        return redirect(url_for(redirect_controller, amazona_id=amazona_id))
    
    return redirect(url_for("documentos.manage_documents_by", amazona_id=amazona_id))


@bp_documents.get("/editar/<int:id>")
@tiene_permiso('ja_update')
def mostrar_editar_documento(id):
    document = find_document_by_id(id)
    kwargs = documents_form()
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
@tiene_permiso('ja_update')
def actualizar(id):
    """Actualizo documento asociado a J/A en MinIO/BD"""
    document = get_data_by_document()
    document['id'] = id  
    update_document(**document)
    flash("Documento editado correctamente")
    return redirect(url_for("documentos.manage_documents"))


@bp_documents.get("/eliminar/<int:id>")
@tiene_permiso('ja_destroy')
def eliminar_documentos(id):
    """Elimino Documento asociado a Amazonas: en MinIO y BD"""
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
    """Descarga el documento"""
    return download_document(id)
