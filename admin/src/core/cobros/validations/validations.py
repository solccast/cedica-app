from src.core.users.models.usuario import Usuario
from src.core.equipo.miembro import Miembro
from src.core.models.amazonas import Amazona
from src.core.cobros.models.cobro import MedioDePagoEnum
from datetime import datetime
from sqlalchemy.orm.exc import NoResultFound
from src.core.database import db

def validar_crear_cobro(data):

    """Verificación de que el campo medio_pago no esté vacío y sea válido."""
    medios_permitidos = [medio.name for medio in MedioDePagoEnum]
    if 'medio_pago' in data and data['medio_pago'] not in medios_permitidos:
        raise ValueError("El medio de pago proporcionado no es válido.")

    """Verificación de que el monto no esté vacío y sea un número positivo."""
    try:
        data['monto'] = float(data['monto'])
    except (ValueError, TypeError):
        raise ValueError("El monto debe ser un número positivo.")
    if 'monto' not in data or not isinstance(data['monto'], (int, float)) or data['monto'] <= 0:
        raise ValueError("El monto debe ser un número positivo.")

    """Verificación de que el campo observaciones no esté vacío y sea una cadena de texto."""
    if 'observaciones' not in data or not isinstance(data['observaciones'], str) or not data['observaciones']:
        raise ValueError("El campo 'observaciones' debe ser una cadena de texto.")

    """Verificación de que el campo 'recibido_por_id' sea un número entero positivo y exista en la tabla miembro."""
    try:
        data['recibido_por_id'] = int(data['recibido_por_id'])
    except (ValueError, TypeError):
        raise ValueError("Debe seleccionar un miembro válido.")
    if 'recibido_por_id' in data:
        if not isinstance(data['recibido_por_id'], int):
            raise ValueError("Debe seleccionar un miembro válido.")
        try:
            """Verifica si existe un miembro con el id de 'recibido_por_id'."""
            db.session.query(Miembro).filter_by(id=data['recibido_por_id']).one()
        except NoResultFound:
            raise ValueError(f"Debe seleccionar un miembro válido.")
    
    """Verificación de que el campo 'amazona_id' sea un número entero positivo y exista en la tabla amazona."""
    try:
        data['amazona_id'] = int(data['amazona_id'])
    except (ValueError, TypeError):
        raise ValueError("Debe seleccionar un jinete o amazona válido.")
    if 'amazona_id' in data:
        if not isinstance(data['amazona_id'], int):
            raise ValueError("Debe seleccionar un jinete o amazona válido.")
        try:
            """Verifica si existe un amazona con el id de 'amazona_id'."""
            db.session.query(Amazona).filter_by(id=data['amazona_id']).one()
        except NoResultFound:
            raise ValueError(f"Debe seleccionar un jinete o amazona válido.")
    

def validar_actualizar_cobro(data):

    """Verificación de que el monto no sea negativo."""
    try:
        if 'monto' in data:
            data['monto'] = float(data['monto'])
    except (ValueError, TypeError):
        raise ValueError("El monto debe ser un número positivo.")
    if 'monto' in data and data['monto'] < 0:
        raise ValueError("El monto no puede ser negativo.")

    """Verificación de que el medio de pago sea uno de los permitidos."""
    medios_permitidos = [medio.name for medio in MedioDePagoEnum]
    if 'medio_pago' in data and data['medio_pago'] not in medios_permitidos:
        raise ValueError("El medio de pago proporcionado no es válido.")

    """Verificación de que la fecha de pago no sea en el futuro."""
    if 'fecha_pago' in data and data['fecha_pago'] > datetime.now():
        raise ValueError("La fecha de pago no puede estar en el futuro.")

    """Verificación de que el campo 'recibido_por_id' sea un número entero positivo y exista en la tabla miembro."""
    try:
        if 'recibido_por_id' in data:
            data['recibido_por_id'] = int(data['recibido_por_id'])
    except (ValueError, TypeError):
        raise ValueError("Debe seleccionar un miembro válido.")
    if 'recibido_por_id' in data:
        if not isinstance(data['recibido_por_id'], int):
            raise ValueError("Debe seleccionar un miembro válido.")
        try:
            """Verifica si existe un miembro con el id de 'recibido_por_id'."""
            db.session.query(Miembro).filter_by(id=data['recibido_por_id']).one()
        except NoResultFound:
            raise ValueError(f"Debe seleccionar un miembro válido.")
    
    """Verificación de que el campo 'amazona_id' sea un número entero positivo y exista en la tabla amazona."""
    try:
        if 'amazona_id' in data:
            data['amazona_id'] = int(data['amazona_id'])
    except (ValueError, TypeError):
        raise ValueError("Debe seleccionar un jinete o amazona válido.")
    if 'amazona_id' in data:
        if not isinstance(data['amazona_id'], int):
            raise ValueError("Debe seleccionar un jinete o amazona válido.")
        try:
            """Verifica si existe un amazona con el id de 'amazona_id'."""
            db.session.query(Amazona).filter_by(id=data['amazona_id']).one()
        except NoResultFound:
            raise ValueError(f"Debe seleccionar un jinete o amazona válido.")