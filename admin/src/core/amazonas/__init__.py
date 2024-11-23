from src.core.amazonas.amazonas import Amazona
from src.core.database import db
from .amazonas import Propuesta_Institucional
from src.core import constants

def create_amazona(**kwargs):
    """Crear Amazona"""
    amazona = Amazona(**kwargs)
    db.session.add(amazona)
    db.session.commit()
    return amazona


def list_amazonas(num_page, per_page):
    """Lista Amazonas"""
    return Amazona.query.paginate(page=num_page, per_page=per_page)


def find_amazona_by_id(id):
    """Metodo que obtiene un jinete/amazona por su id"""
    return Amazona.query.get_or_404(id)


def update_amazona(**kwargs):
    """Metodo que actualiza un jinete/amazona"""
    amazona = find_amazona_by_id(kwargs.get("id"))
    if amazona is None:
        return None

    amazona.update(**kwargs)
    db.session.commit()

    return amazona


def delete_amazona(id):
    """Metodo que elimina un jinete/amazona"""
    amazona = find_amazona_by_id(id)
    # Eliminar amazona (borrado en cascada de los documentos)
    if amazona:
        amazona.eliminar()
    return amazona


def buscar_por_nombre(nombre, num_page=1, per_page=constants.PER_PAGE, orden=None):
    """Filtra amazonas por nombre con paginación y ordenación."""
    query = Amazona.query.filter(Amazona.nombre.ilike(f"%{nombre}%"))
    if orden:
        query = ordenar_por_campo(query, 'nombre', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_apellido(apellido, num_page=1, per_page=constants.PER_PAGE, orden='asc'):
    """Filtra amazonas por apellido con paginación y ordenación."""
    query = Amazona.query.filter(Amazona.apellido.ilike(f"%{apellido}%"))
    if orden:
        query = ordenar_por_campo(query, 'apellido', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_profesionales(profesionales, num_page=1, per_page=constants.PER_PAGE, orden=None):
    """Filtra amazonas por profesionales asociados con paginación y ordenación."""
    query = Amazona.query.filter(Amazona.profesionales_asociados.ilike(f"%{profesionales}%"))
    if orden:
        query = ordenar_por_campo(query, 'profesionales_asociados', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_dni(dni, num_page=1, per_page=constants.PER_PAGE, orden=None):
    """Filtra amazonas por DNI con paginación y ordenación."""
    query = Amazona.query.filter(Amazona.dni.ilike(f"%{dni}%"))
    if orden:
        query = ordenar_por_campo(query, 'dni', orden)
    return query.paginate(page=num_page, per_page=per_page)


def buscar_por_tipo(tipo, valor, num_page=1, per_page=5, orden=None):
    """
    Filtra amazonas según el tipo con paginación y ordenación.
    El match generado por el sig. diccionario lo define la función list_and_filters en helpers/amazonas.py,
    asociando la clave al filtro en minúscula
    """
    funciones_busqueda = {
        'nombre': buscar_por_nombre,
        'apellido': buscar_por_apellido,
        'dni': buscar_por_dni,
        'profesionales que lo atienden': buscar_por_profesionales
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
            ordered_query = query.order_by(getattr(Amazona, campo).asc())
        else:
            ordered_query = query.order_by(getattr(Amazona, campo).desc())
    except Exception as e:
        print(f"Error en la ordenación: {e}")
        raise
    return ordered_query


def get_propuestas_laborales():
    return Propuesta_Institucional.valores()