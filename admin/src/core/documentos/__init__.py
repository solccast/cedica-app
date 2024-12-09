from datetime import datetime
from src.core.documentos.documentos import Document, Tipos_Documentos
from src.core.database import db
from src.core import constants


def create_document(**kwargs):
    """Crear Document"""
    document = Document(**kwargs)
    db.session.add(document)
    db.session.commit()
    return document


def list_documents(num_page, per_page=constants.PER_PAGE):
    """Lista Documents"""
    return Document.query.paginate(page=num_page, per_page=per_page)


def find_document_by_id(id):
    """Metodo que obtiene un Document por su id"""
    return Document.query.get_or_404(id)


def update_document(**kwargs):
    """Metodo que actualiza un Documento"""
    document = find_document_by_id(kwargs.get("id"))
    if document is None:
        return None
    document.update(**kwargs)
    db.session.commit()

    return document


def delete_document(id):
    """Metodo que elimina un Documento asociado a un J/A"""
    document = find_document_by_id(id)
    if document:
        document.eliminar()
    return document


def filtrar_documentos_por_amazona(amazona_id, query):
    """Agrega el filtro por amazona_id a una consulta de documentos."""
    return query.filter(Document.amazona_id == amazona_id)


def get_tipos_de_documentos():
    """Obtiene posibles tipos/categorias de docs."""
    return Tipos_Documentos.valores()


def filtros_validos(tipo, orden):
        """Verifica si los parámetros de filtro son válidos."""
        filtros_permitidos = ['titulo', 'tipo', 'fecha de subida']
        ordenes_permitidas = ['asc', 'desc']
        return (tipo in filtros_permitidos) and (orden in ordenes_permitidas)


def obtener_documentos_filtrados(query_params, num_page, amazona_id):
    """Lógica para manejar filtros y obtener documentos paginados."""
    term = query_params.get('term')
    tipo = query_params.get('tipo')
    orden = query_params.get('orden', 'asc')
    if not term or not tipo:
        query = Document.query.filter(Document.amazona_id == amazona_id)
        return query.paginate(page=num_page, per_page=constants.PER_PAGE)
    if not filtros_validos(tipo, orden):
        raise ValueError("Tipo de búsqueda no válido.")
    
    return filtrar_por_tipo(
        tipo=tipo,
        amazona_id=amazona_id,
        valor=term,
        num_page=num_page,
        orden=orden
    )


def buscar_por_titulo(titulo, amazona_id, num_page=1, per_page=constants.PER_PAGE, orden='asc'):
    """Filtra documentos por título relacionados con una amazona, con paginación y ordenación."""
    query = Document.query.filter(Document.titulo.ilike(f"%{titulo}%"))
    if amazona_id:
        query = filtrar_documentos_por_amazona(amazona_id, query)
    if orden:
        query = ordenar_por_campo(query, 'titulo', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_tipo(tipo, amazona_id, num_page=1, per_page=constants.PER_PAGE, orden='asc'):
    """Filtra documentos por tipo relacionados con una amazona, con paginación y ordenación."""
    query = Document.query.filter(Document.tipo.ilike(f"%{tipo}%"))
    if amazona_id:
        query = filtrar_documentos_por_amazona(amazona_id, query)
    if orden:
        query = ordenar_por_campo(query, 'tipo', orden)
    return query.paginate(page=num_page, per_page=per_page)


def filtrar_por_tipo(tipo, valor, amazona_id=None, num_page=1, per_page=constants.PER_PAGE, orden='asc'):
    """Filtra documentos por un tipo específico relacionados con una amazona."""
    funciones_busqueda = {
        'titulo': buscar_por_titulo,
        'tipo': buscar_por_tipo,
        'fecha de subida': buscar_por_fecha,
    }
    buscar_func = funciones_busqueda.get(tipo)
    return buscar_func(valor, amazona_id, num_page=num_page, per_page=per_page, orden=orden)


def ordenar_por_campo(query, campo, orden):
    """Ordena los resultados por un campo especificado antes de paginar."""
    try:
        if orden == 'asc':
            return query.order_by(getattr(Document, campo).asc())
        else:
            return query.order_by(getattr(Document, campo).desc())
    except AttributeError as e:
        raise ValueError(f"El campo '{campo}' no es válido para ordenar.") from e


def validar_formato_fecha(fecha_str):
    """Valida si el string proporcionado tiene un formato de fecha válido y lo convierte a datetime."""
    formatos = ['%Y/%m/%d', '%Y-%m-%d']  # Lista de formatos válidos
    for formato in formatos:
        try:
            return datetime.strptime(fecha_str, formato)  # Retorna la fecha convertida
        except ValueError:
            pass  # Si ocurre un ValueError, se continúa con el siguiente formato
    return None


def buscar_por_fecha(fecha, amazona_id, num_page=1, per_page=constants.PER_PAGE, orden='asc'):
    """Filtra documentos por fecha relacionados con una amazona, con validación, paginación y ordenación."""
    fecha_valida = validar_formato_fecha(fecha)
    if not fecha_valida:
        return None
    inicio_dia = fecha_valida.replace(hour=0, minute=0, second=0, microsecond=0)
    fin_dia = fecha_valida.replace(hour=23, minute=59, second=59, microsecond=999999)

    query = Document.query.filter(Document.fecha_subida >= inicio_dia, 
                                  Document.fecha_subida <= fin_dia)
    if amazona_id:
        query = filtrar_documentos_por_amazona(amazona_id, query)
    if orden:
        query = ordenar_por_campo(query, 'fecha_subida', orden)
    return query.paginate(page=num_page, per_page=per_page)