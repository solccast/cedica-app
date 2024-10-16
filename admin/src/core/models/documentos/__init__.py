from datetime import datetime
from src.core.models.documentos.documentos import Document
from src.core.database import db


def create_document(**kwargs):
    """Crear Document"""
    document = Document(**kwargs)
    db.session.add(document)
    db.session.commit()
    return document


def list_documents(num_page, per_page):
    """Lista Documents"""
    return Document.query.paginate(page=num_page, per_page=per_page)  # falta.filter_by(eliminado=False). post query


def find_document_by_id(id):
    """Metodo que obtiene un jinete/Document por su id"""
    return Document.query.filter_by(id=id).first()


def find_documents_by_amazon(amazon_id, num_page):
    """Metodo que obtiene un jinete/Document por su id"""
    return Document.query.filter_by(amazona_id=amazon_id).paginate(page=num_page, per_page=5)


def update_document(**kwargs):
    """Metodo que actualiza un Documento"""
    document = find_document_by_id(kwargs.get("id"))
    if document is None:
        return None

    document.update(**kwargs)
    db.session.commit()

    return document


def delete_document(id):
    """Metodo que elimina un Documento"""
    document = find_document_by_id(id)
    if document:
        document.eliminar()
    return document


def buscar_por_titulo(titulo, num_page=1, per_page=5, orden=None):
    """Filtra Documents por nombre con paginación y ordenación."""
    query = Document.query.filter(Document.titulo.ilike(f"%{titulo}%"))
    if orden:
        query = ordenar_por_campo(query, 'titulo', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_tipos(tipo, num_page=1, per_page=5, orden='asc'):
    """Filtra Documents por apellido con paginación y ordenación."""
    query = Document.query.filter(Document.tipo.ilike(f"%{tipo}%"))
    if orden:
        query = ordenar_por_campo(query, 'tipo', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_fecha_subida(fecha, num_page=1, per_page=5, orden=None):
    """Filtra Documents por DNI con paginación y ordenación."""
    fecha_valida = validar_formato_fecha(fecha)
    query = Document.query.filter(Document.fecha_subida.ilike(f"%{fecha_valida}%"))
    if orden:
        query = buscar_por_fecha(fecha, num_page=num_page, per_page=per_page, orden=orden)
    return query


def buscar_por_tipo(tipo, valor, num_page=1, per_page=5, orden=None):
    """Filtra Documents según el tipo con paginación y ordenación."""
    funciones_busqueda = {
        'titulo': buscar_por_titulo,
        'tipo': buscar_por_tipos,
        'fecha de subida': buscar_por_fecha_subida,
    }
    buscar_func = funciones_busqueda.get(tipo)
    if buscar_func:
        return buscar_func(valor, num_page=num_page, per_page=per_page, orden=orden)
    else:
        raise ValueError(f"Tipo de búsqueda no válido. (Tipo => {tipo}, Valor => {valor})")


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


def validar_formato_fecha(fecha_str):
    """Valida si el string proporcionado tiene un formato de fecha válido y lo convierte a datetime."""
    formatos = ['%Y/%m/%d', '%Y-%m-%d']  # Lista de formatos válidos
    for formato in formatos:
        try:
            # Intenta convertir el string en una fecha válida
            return datetime.strptime(fecha_str, formato)  # Retorna la fecha convertida
        except ValueError:
            pass  # Si ocurre un ValueError, se continúa con el siguiente formato
    # Si no se pudo convertir con ninguno de los formatos, retorna None
    return None


def buscar_por_fecha(fecha, num_page=1, per_page=5, orden=None):
    """Filtra Document por una fecha específica con validación y permite ordenación y paginación."""
    # Verificar si la fecha tiene un formato válido
    fecha_valida = validar_formato_fecha(fecha)
    if not fecha_valida:
        # Si el formato de fecha no es válido, retorna una consulta vacía o una acción alternativa
        print(f"Error: Formato de fecha '{fecha}' no válido. No se realizará la búsqueda.")
        return None  # También puedes devolver una consulta vacía: Document.query.filter(False)

    # Usar la fecha válida para filtrar por documentos con la misma fecha (sin considerar horas)
    inicio_dia = fecha_valida.replace(hour=0, minute=0, second=0, microsecond=0)
    fin_dia = fecha_valida.replace(hour=23, minute=59, second=59, microsecond=999999)

    query = Document.query.filter(Document.fecha_subida >= inicio_dia, 
                                   Document.fecha_subida <= fin_dia)

    # Ordenar si se especifica un criterio de ordenación
    if orden:
        query = ordenar_por_campo(query, 'fecha_subida', orden)

    # Paginar los resultados
    return query.paginate(page=num_page, per_page=per_page)