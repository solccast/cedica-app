from src.core.database import db
from src.core.payments.models.pay import Pago, TipoPago
from src.core import constants

def obtener_pagos(filtros, page=1, per_page=constants.PER_PAGE):
    """
    Método que realiza la consulta de los pagos en la base de datos.
    """
    query = db.session.query(Pago)
    
    # Filtrar por rango de fechas
    if 'fecha_inicio' in filtros and filtros['fecha_inicio'] and 'fecha_fin' in filtros and filtros['fecha_fin']:
        fecha_inicio = filtros['fecha_inicio']
        fecha_fin = filtros['fecha_fin']
        query = query.filter(Pago.fecha_pago.between(fecha_inicio, fecha_fin))

    # Filtrar por tipo de pago
    if filtros.get('tipo_pago') and filtros['tipo_pago'] != "":
        query = query.filter(Pago.tipo_pago == TipoPago[filtros['tipo_pago']])
    
    # Ordenación por fecha de pago
    if 'sort_by' in filtros and ('order' in filtros):
        if filtros['sort_by'] == 'fecha_pago':
            query = query.order_by(Pago.fecha_pago.desc() if filtros['order'] == 'desc' else Pago.fecha_pago.asc())
    else:
        query = query.order_by(Pago.created_at.desc() if filtros['order'] == 'desc' else Pago.created_at.asc())
    # Paginación
    return query.paginate(page=page, per_page=per_page, error_out=False)


def crear_pago(**data):
    """
    Crear un nuevo pago en la base de datos.
    """
    nuevo_pago = Pago(**data)
    db.session.add(nuevo_pago)
    db.session.commit()
    return nuevo_pago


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