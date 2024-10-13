from src.core.models.amazonas.amazonas import Amazona
from src.core.database import db


def create_amazona(**kwargs):
    """Crear Amazona"""
    amazona = Amazona(**kwargs)
    db.session.add(amazona)
    db.session.commit()
    return amazona


def list_amazonas(num_page, per_page):
    """Lista Amazonas"""
    return Amazona.query.paginate(page=num_page, per_page=per_page) #falta.filter_by(eliminado=False). post query


def find_amazona_by_id(id):
    """Metodo que obtiene un jinete/amazona por su id"""
    return Amazona.query.filter_by(id=id).first()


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
    if amazona:
        amazona.eliminar()
        amazona.commit() 

    return amazona