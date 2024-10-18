from src.core.models.amazonas.amazonas import Propuesta_Institucional
from src.core.equipo import Condicion, PuestoLaboral, Profesion
from src.core import equipo

def validar_profesion(nombre_profesion):
    return hasattr(Profesion, nombre_profesion)


def validar_puesto_laboral(nombre_puesto):
    return hasattr(PuestoLaboral, nombre_puesto)


def validar_condicion(nombre_condicion):
    return hasattr(Condicion, nombre_condicion)

def validar_email(email):
    return not bool(equipo.find_miembro_by_email(email))

def corregir_fecha(fecha):
    """
    Setea la fecha a None si es una cadena vacia
    """
    if fecha == "":
        fecha = None


def verificar_dni(dni):
    """
    Verifica que el dni del nuevo miembro no se encuentre actualmente en la base de datos
    """

    return not bool(equipo.find_miembro_by_dni(dni))
    

def validar_propuesta_institucional(prop):
    return hasattr(Propuesta_Institucional, prop)