from src.core.amazonas.amazonas import Amazona
from src.core.database import db
from .amazonas import Propuesta_Institucional
from src.core import constants
from sqlalchemy import func, desc, case


def create_amazona(**kwargs):
    """Crear Amazona"""
    amazona = Amazona(**kwargs)
    db.session.add(amazona)
    db.session.commit()
    return amazona


def list_amazonas(num_page, per_page=constants.PER_PAGE):
    """Lista Amazonas"""
    return Amazona.query.paginate(page=num_page, per_page=per_page)


def find_amazona_by_id(id):
    """Metodo que obtiene un jinete/amazona por su id"""
    return Amazona.query.get_or_404(id)


def exist_amazona_by_id(id):
    """Retorna si existe una amazona con el id dicho"""
    return db.session.query(Amazona).filter_by(id=id).first() is not None


def update_amazona(**kwargs):
    """Metodo que actualiza un jinete/amazona"""
    amazona = find_amazona_by_id(kwargs.get("id"))
    if amazona is None:
        return None
    amazona.update(**kwargs)
    db.session.commit()

    return amazona


def delete_amazona(amazona):
    """Metodo que elimina un jinete/amazona"""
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


def buscar_por_tipo(tipo, valor, num_page=1, per_page=constants.PER_PAGE, orden=None):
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
    if orden == 'asc':
        ordered_query = query.order_by(getattr(Amazona, campo).asc())
    else:
        ordered_query = query.order_by(getattr(Amazona, campo).desc())
   
    return ordered_query


def get_propuestas_laborales():
    """Retorna los valores de las propuestas institucionales ofrecidas"""
    return Propuesta_Institucional.valores()


#Funciones relacionadas al módulo de estadísticas

def get_by_discapacidad():
    """Retorna los J/A agrupados por la discapacidad (si es que posee)"""
    return db.session.query(Amazona.tipo_disc, func.count(Amazona.id)).filter(Amazona.certificado_discapacidad == True).group_by(Amazona.tipo_disc).all()


def get_by_job_ranking():
    """Retorna los J/A agrupados por el rol profesional que cumplen en la institución"""
    return db.session.query(Amazona.trabajo_profesion, func.count(Amazona.id)).filter(Amazona.trabajo_profesion.in_(Propuesta_Institucional.valores())).group_by(Amazona.trabajo_profesion).order_by(desc(func.count(Amazona.id))).all()


def get_becados():
    """Retorna el total de J/A becados y no becados"""
    return db.session.query(
        func.sum(case((Amazona.posee_beca == True, 1), else_=0)).label('becados'),
        func.sum(case((Amazona.posee_beca == False, 1), else_=0)).label('no_becados')
    ).one()
    

def get_total():
    """Retorna el total de J/A"""
    return db.session.query(func.count(Amazona.id)).scalar()
    

def get_pensionados_total():
    """Retorna el total de J/A que poseen algún tipo de pensión"""
    return db.session.query(func.count(Amazona.id)).filter_by(posee_pension=True).scalar()


def get_by_obra_social():
    """Retorna las amazonas agrupadas por la obra social que poseen"""
    return db.session.query(Amazona.obra_social, func.count(Amazona.id)).group_by(Amazona.obra_social).all()


def get_by_deuda():
    return db.session.query(func.count(Amazona.id)).filter_by(tiene_deuda=True).scalar()


def get_by_dni(dni):
    return Amazona.query.filter_by(dni=dni).first()


def count_by_dni(dni):
    return Amazona.query.filter_by(dni=dni)