from src.core.database import db
from src.core.payments.models.pay import Pago

def obtener_pagos(filtros):
    query = db.session.query(Pago)
       
    # Ordenación por fecha de pago (ascendente o descendente)
    if 'sort_by' in filtros and filtros['sort_by'] == 'fecha_pago':
        order = filtros.get('order', 'asc')  # Orden ascendente por defecto
        query = query.order_by(Pago.fecha_pago.desc() if order == 'desc' else Pago.fecha_pago.asc())
    
    return query.all()


def crear_pago(data):
    nuevo_pago = Pago(**data)
    db.session.add(nuevo_pago)
    db.session.commit()

def obtener_pago_id(pago_id):
    return Pago.query.get(pago_id)

def actualizar_pago(pago_id, data):
    pago = Pago.query.get(pago_id)
    for key, value in data.items():
        setattr(pago, key, value)
    db.session.commit()

def eliminar_pago(pago_id):
    pago = Pago.query.get(pago_id)
    db.session.delete(pago)
    db.session.commit()