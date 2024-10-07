from src.core.equipo.miembro import Miembro, Profesion, PuestoLaboral, Condicion
from src.core.database import db


def create_miembro(**kwargs):
    """
        Metodo que crea un miembro en la base de datos
    """

    miembro = Miembro(**kwargs)
    db.session.add(miembro)
    db.session.commit()
    return miembro


def list_miembros():
    """
        Metodo que lista los miembros
    """
    return Miembro.query.all()


def find_miembro_by_id(id):
    """
        Metodo que obtiene un miembro por su id
    """
    return Miembro.query.filter_by(id=id).first()


def find_miembro_by_email(email):
    """
        Metodo que obtiene un miembro por su email
    """
    return Miembro.query.filter_by(email=email).first()



def update_miembro(**kwargs):
    """
        Metodo que actualiza un miembro
    """

    miembro = find_miembro_by_id(kwargs.get("id"))

    if miembro is None:
        return None

    miembro.update(**kwargs)
    db.session.commit()

    return miembro


def delete_miembro(id):
    """
        Metodo que elimina un miembro
    """
    # FALTA ELIMINAR POR CASCADA 
    miembro = find_miembro_by_id(id)
    if miembro:
        miembro.eliminar()
        miembro.commit() 

    return miembro


def obtener_profesiones():
    """
        Metodo que obtiene las profesiones
    """
    return Profesion.valores()


def obtener_puestos_laborales():
    """
        Metodo que obtiene los puestos laborales
    """
    return PuestoLaboral.valores()


def obtener_condiciones():
    """
        Metodo que obtiene las condiciones
    """
    return Condicion.valores()


def condicion_existe(nombre_condicion):
    """
        Metodo que verifica si una condicion existe
    """
    return (nombre_condicion in obtener_condiciones())


def puesto_laboral_existe(nombre_puesto):
    """
        Metodo que verifica si un puesto laboral existe
    """
    return (nombre_puesto in obtener_puestos_laborales())


def profesion_existe(nombre_profesion):
    """
        Metodo que verifica si una profesion existe
    """
    return (nombre_profesion in obtener_profesiones())