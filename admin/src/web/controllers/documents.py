from src.web.helpers.documentos import documents_form, list_documents, get_data_by_document
from src.core.models.documentos import find_document_by_id, delete_document
from flask import Blueprint, render_template, request, redirect, flash, url_for

bp_documents = Blueprint("documentos", __name__, url_prefix="/docs")

@bp_documents.get("/")
def manage_documents():
    """Listar o filtrar amazonas y jinetes."""
    
    # Obtener parámetros de búsqueda
    #query_params = request.args.to_dict()
    num_page = request.args.get('page', 1, type=int)

    docs = list_documents(num_page=num_page)
    data = documents_form(num_page)
    
    return render_template("documentos/list_documents.html",controlador="documentos.manage_documents", docs=docs, num_page=num_page, data=data, doc=None) # query=query_params


@bp_documents.get("crear_documento")
def crear_documento():
    """Retorna el template para visualizar el form de documentos."""
    kwargs = documents_form()
    return render_template("create_document.html", **kwargs)

    
@bp_documents.get("/editar/<int:id>")
def editar_documento(id):
    document = document.find_document_by_id(id)
    kwargs = documents_form()
    return render_template("create_amazon.html", doc=document, **kwargs)


@bp_documents.post("/editar/<int:id>")
def editar(id):
    document = get_data_by_document()
    document['id'] = id  
    document.update_document(**document)
    flash("Documento editado correctamente")
    return redirect(url_for("documentos.manage_documents"))


@bp_documents.get("/eliminar/<int:id>")
def eliminar_amazonas(id):
    delete_document(id)
    flash("Amazona/Jinete eliminado correctamente", "success")
    return redirect(url_for('amazonas.manage_amazonas'))

    