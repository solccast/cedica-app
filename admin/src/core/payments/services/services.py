from src.core.database import db
from src.core.payments.models.pay import Pago

def obtener_pagos(filtros):
    query = db.session.query(Pago)
    
    if 'beneficiario' in filtros:
        query = query.filter(Pago.beneficiario.like(f"%{filtros['beneficiario']}%"))
    if 'fecha_inicio' in filtros and 'fecha_fin' in filtros:
        query = query.filter(Pago.fecha_pago.between(filtros['fecha_inicio'], filtros['fecha_fin']))
    if 'tipo_pago' in filtros:
        query = query.filter(Pago.tipo_pago == filtros['tipo_pago'])
    if 'sort_by' in filtros:
        order = filtros.get('order', 'asc')
        query = query.order_by(getattr(Pago, filtros['sort_by']).desc() if order == 'desc' else getattr(Pago, filtros['sort_by']).asc())
    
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