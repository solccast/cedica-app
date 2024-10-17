from src.core.database import db
from src.core.payments.models.pay import Pago


def create_pago(**kwargs):
    """
    Método que crea un pago en la base de datos
    """
    pago = Pago(**kwargs)
    db.session.add(pago)
    db.session.commit()
    return pago


def list_pagos():
    """
    Método que lista todos los pagos
    """
    return Pago.query.all()


def find_pago_by_id(id):
    """
    Método que obtiene un pago por su id
    """
    return Pago.query.filter_by(id=id).first()


def update_pago(**kwargs):
    """
    Método que actualiza un pago
    """
    pago = find_pago_by_id(kwargs.get("id"))

    if pago is None:
        return None

    for key, value in kwargs.items():
        setattr(pago, key, value)

    db.session.commit()
    return pago


def delete_pago(id):
    """
    Método que elimina un pago por su id
    """
    pago = find_pago_by_id(id)
    
    if pago:
        db.session.delete(pago)
        db.session.commit()

    return pago


def obtener_tipos_de_pago():
    """
    Devuelve una lista de los tipos de pago disponibles
    """
    return ["transferencia", "efectivo", "cheque"]


def tipo_de_pago_existe(tipo_pago):
    """
    Verifica si el tipo de pago proporcionado es válido
    """
    return tipo_pago in obtener_tipos_de_pago()