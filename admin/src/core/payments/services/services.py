from src.core.database import db
from src.core.payments.models.pay import Pago
from src.core import constants

def obtener_pagos(filtros, page=1, per_page=constants.PER_PAGE):
    query = db.session.query(Pago)
    
    # Filtrar por rango de fechas
    if filtros.get('fecha_inicio'):
        query = query.filter(Pago.fecha_pago >= filtros['fecha_inicio'])
    if filtros.get('fecha_fin'):
        query = query.filter(Pago.fecha_pago <= filtros['fecha_fin'])
    
    # Filtrar por tipo de pago
    if filtros.get('tipo_pago') and filtros['tipo_pago'] != "":
        query = query.filter(Pago.tipo_pago == filtros['tipo_pago'])
    
    # Ordenación por fecha de pago
    if 'sort_by' in filtros and filtros['sort_by'] == 'fecha_pago':
        order = filtros.get('order', 'asc')  # Ascendente por defecto
        query = query.order_by(Pago.fecha_pago.desc() if order == 'desc' else Pago.fecha_pago.asc())

    # Paginación
    return query.paginate(page=page, per_page=per_page, error_out=False)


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

def eliminar_pago_por_id(pago_id):
    pago = Pago.query.get(pago_id)
    if not pago:
        raise ValueError("El pago no existe")
    db.session.delete(pago)
    db.session.commit()