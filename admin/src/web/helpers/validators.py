from src.core.equipo import Condicion, PuestoLaboral, Profesion

def validar_profesion(nombre_profesion):
    return hasattr(Profesion, nombre_profesion)


def validar_puesto_laboral(nombre_puesto):
    return hasattr(PuestoLaboral, nombre_puesto)

def validar_condicion(nombre_condicion):
    return hasattr(Condicion, nombre_condicion)


def corregir_fecha(fecha):
    """
    Setea la fecha a None si es una cadena vacia
    """
    if fecha == "":
        fecha = None