from src.core.users.models.usuario import Usuario
from src.core.equipo.miembro import Miembro
from src.core.amazonas import Amazona
from src.core.cobros.models.cobro import Cobro
from src.core.cobros.models.cobro import MedioDePagoEnum
from datetime import datetime
from sqlalchemy.orm.exc import NoResultFound
from src.core.database import db

def validar_medio_pago(medio_pago):
    """Verificación de que el campo medio_pago no esté vacío y sea válido."""

    if not medio_pago:
        raise ValueError("El campo 'medio de pago' no puede estar vacío.")
    medios_permitidos = [medio.name for medio in MedioDePagoEnum]
    if medio_pago not in medios_permitidos:
        raise ValueError("El medio de pago proporcionado no es válido.")


def validar_monto(monto):
    """Verificación de que el monto no esté vacío y sea un número positivo."""

    if not monto:
        raise ValueError("El campo 'monto' no puede estar vacío.")
    try:
        monto = float(monto)
        if monto < 0:
            raise ValueError("El monto debe ser un número positivo.")
    except (ValueError, TypeError):
        raise ValueError("El monto debe ser un número positivo.")


def validar_observaciones(observaciones):
    """Verificación de que el campo observaciones no esté vacío y sea una cadena de texto."""

    if not observaciones:
        raise ValueError("El campo 'observaciones' no puede estar vacío.")
    if not isinstance(observaciones, str):
        raise ValueError("Observaciones debe ser una cadena de texto.")


def validar_recibido_por_id(recibido_por_id):
    """Verificación de que el campo 'recibido_por_id' sea un número entero positivo y exista en la tabla miembro."""

    if not recibido_por_id:
        raise ValueError("Debe seleccionar un miembro.")
    try:
        recibido_por_id = int(recibido_por_id)
        db.session.query(Miembro).filter_by(id=recibido_por_id).one()
    except (ValueError, TypeError, NoResultFound):
        raise ValueError("Debe seleccionar un miembro válido.")


def validar_amazona_id(amazona_id):
    """Verificación de que el campo 'amazona_id' sea un número entero positivo y exista en la tabla amazona."""

    if not amazona_id:
        raise ValueError("Debe seleccionar un jinete o amazona.")
    try:
        amazona_id = int(amazona_id)
        db.session.query(Amazona).filter_by(id=amazona_id).one()
    except (ValueError, TypeError, NoResultFound):
        raise ValueError("Debe seleccionar un jinete o amazona válido.")


def validar_fecha_pago(fecha_pago):
    """Verificación de que la fecha de pago no sea en el futuro."""

    if not fecha_pago:
        raise ValueError("El campo 'fecha de pago' no puede estar vacío.")
    try:
        fecha_pago = datetime.strptime(fecha_pago, '%Y-%m-%dT%H:%M')
        if fecha_pago > datetime.now():
            raise ValueError("La fecha de pago no puede ser posterior a la fecha actual.")  
    except (TypeError, ValueError):
        raise ValueError("La fecha de pago no es válida.")


def validar_crear_cobro(data):
    """Validación de los campos para crear un cobro."""

    validar_medio_pago(data['medio_pago'])
    validar_monto(data['monto'])
    validar_observaciones(data['observaciones'])
    validar_recibido_por_id(data['recibido_por_id'])
    validar_amazona_id(data['amazona_id'])
    

def validar_actualizar_cobro(data):
    """Validación de los campos para actualizar un cobro."""

    validar_medio_pago(data['medio_pago'])
    validar_monto(data['monto'])
    validar_observaciones(data['observaciones'])
    validar_recibido_por_id(data['recibido_por_id'])
    validar_amazona_id(data['amazona_id'])
    validar_fecha_pago(data['fecha_pago'])


def validar_eliminar_cobro(cobro_id):
    """Validación de que el ID del cobro sea válido y exista en la base de datos."""
       
    try:
        db.session.query(Cobro).filter_by(id=cobro_id).one()
    except NoResultFound:
        raise ValueError(f"No existe el cobro solicitado.")
    

def validar_filtro_fecha(fecha_inicio, fecha_fin):
    """Validación de que ambas fechas existan y sean válidas."""

    if (fecha_inicio and not fecha_fin) or (not fecha_inicio and fecha_fin):
        raise ValueError("Ambas fechas deben ser proporcionadas.")