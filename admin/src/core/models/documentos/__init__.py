from src.core.models.documentos.documentos import Document
from src.core.database import db


def create_document(**kwargs):
    """Crear Document"""
    document = Document(**kwargs)
    db.session.add(Document)
    db.session.commit()
    return document


def list_documents(num_page, per_page):
    """Lista Documents"""
    return Document.query.paginate(page=num_page, per_page=per_page)  # falta.filter_by(eliminado=False). post query


def find_document_by_id(id):
    """Metodo que obtiene un jinete/Document por su id"""
    return Document.query.filter_by(id=id).first()


def update_document(**kwargs):
    """Metodo que actualiza un Documento"""
    document = find_document_by_id(kwargs.get("id"))
    if document is None:
        return None

    document.update(**kwargs)
    db.session.commit()

    return document


def delete_document(id):
    """Metodo que elimina un jinete/Document"""
    document = find_document_by_id(id)
    if document:
        document.eliminar()
        document.commit() 

    return document

@staticmethod
def buscar_por_nombre(nombre, num_page=1, per_page=5, orden=None):
    """Filtra Documents por nombre con paginación y ordenación."""
    query = Document.query.filter(Document.nombre.ilike(f"%{nombre}%"))
    if orden:
        query = Document.ordenar_por_campo(query, 'nombre', orden)
    return query.paginate(page=num_page, per_page=per_page)

@staticmethod
def buscar_por_apellido(apellido, num_page=1, per_page=5, orden='asc'):
    """Filtra Documents por apellido con paginación y ordenación."""
    query = Document.query.filter(Document.apellido.ilike(f"%{apellido}%"))
    if orden:
        query = Document.ordenar_por_campo(query, 'apellido', orden)
    return query.paginate(page=num_page, per_page=per_page)

@staticmethod
def buscar_por_profesionales(profesionales, num_page=1, per_page=5, orden=None):
    """Filtra Documents por profesionales asociados con paginación y ordenación."""
    query = Document.query.filter(Document.profesionales_asociados.ilike(f"%{profesionales}%"))
    if orden:
        query = Document.ordenar_por_campo(query, 'profesionales', orden)
    return query.paginate(page=num_page, per_page=per_page)

@staticmethod
def buscar_por_dni(dni, num_page=1, per_page=5, orden=None):
    """Filtra Documents por DNI con paginación y ordenación."""
    query = Document.query.filter(Document.dni.ilike(f"%{dni}%"))
    if orden:
        query = Document.ordenar_por_campo(query, 'dni', orden)
    return query.paginate(page=num_page, per_page=per_page)

@staticmethod
def buscar_por_tipo(tipo, valor, num_page=1, per_page=5, orden=None):
    """Filtra Documents según el tipo con paginación y ordenación."""
    funciones_busqueda = {
        'nombre': Document.buscar_por_nombre,
        'apellido': Document.buscar_por_apellido,
        'dni': Document.buscar_por_dni,
        'Profesionales': Document.buscar_por_profesionales
    }
    buscar_func = funciones_busqueda.get(tipo)
    if buscar_func:
        return buscar_func(valor, num_page=num_page, per_page=per_page, orden=orden)
    else:
        raise ValueError(f"Tipo de búsqueda no válido. (Tipo => {tipo}, Valor => {valor})")

@staticmethod
def ordenar_por_campo(query, campo, orden):
    """Ordena los resultados por un campo especificado antes de paginar."""
    try:
        if orden == 'asc':
            ordered_query = query.order_by(getattr(Document, campo).asc())
        else:
            ordered_query = query.order_by(getattr(Document, campo).desc())
    except Exception as e:
        print(f"Error en la ordenación: {e}")
        raise
    return ordered_query
