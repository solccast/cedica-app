from datetime import datetime
from src.core.database import db
from src.core.payments.models.pay import Pago

"""Validación de los datos ingresados para registrar un pago."""
def validar_registro_pago(data):
    
    """Verificación que los campos beneficiario, monto, fecha_pago y tipo_pago no sean vacíos."""
    for campo in ['beneficiario', 'monto', 'fecha_pago', 'tipo_pago']:
        if not data.get(campo):
            raise ValueError(f"El campo {campo} no puede estar vacío.")
    
    """Verificación que el monto sea un número positivo."""
    if not isinstance(data['monto'], (int, float)) or data['monto'] <= 0:
        raise ValueError("El campo 'monto' debe ser un número positivo.")
    
    """Verificación que la fecha de pago sea una fecha válida."""
    try:
        fecha_pago = datetime.strptime(data['fecha_pago'], '%Y-%m-%d')
    except ValueError:
        raise ValueError("El campo 'fecha_pago' debe ser una fecha válida en formato AAAA-MM-DD.")
    
    """Verificación que el tipo de pago sea uno de los permitidos."""
    tipos_permitidos = ['transferencia', 'efectivo', 'cheque']
    if data['tipo_pago'] not in tipos_permitidos:
        raise ValueError("El tipo de pago proporcionado no es válido.")
    
    """Verificación opcional del campo descripción, si existe, que no sea demasiado largo."""
    if 'descripcion' in data and len(data['descripcion']) > 255:
        raise ValueError("El campo 'descripción' no puede superar los 255 caracteres.")


"""Validación de los datos ingresados para actualizar un pago."""
def validar_actualizar_pago(pago_id, data):
    
    """Verificación que el pago existe."""
    pago = Pago.query.get(pago_id)
    if not pago:
        raise ValueError("El pago no existe.")
    
    """Verificación que los campos beneficiario, monto, fecha_pago y tipo_pago no sean vacíos en caso de que se reciban."""
    for campo in ['beneficiario', 'monto', 'fecha_pago', 'tipo_pago']:
        if campo in data and not data[campo]:
            raise ValueError(f"El campo {campo} no puede estar vacío.")
    
    """Verificación que el monto, si se proporciona, sea un número positivo."""
    if 'monto' in data and (not isinstance(data['monto'], (int, float)) or data['monto'] <= 0):
        raise ValueError("El campo 'monto' debe ser un número positivo.")
    
    """Verificación que la fecha de pago, si se proporciona, sea una fecha válida."""
    if 'fecha_pago' in data:
        try:
            fecha_pago = datetime.strptime(data['fecha_pago'], '%Y-%m-%d')
        except ValueError:
            raise ValueError("El campo 'fecha_pago' debe ser una fecha válida en formato AAAA-MM-DD.")
    
    """Verificación que el tipo de pago, si se proporciona, sea uno de los permitidos."""
    if 'tipo_pago' in data and data['tipo_pago'] not in ['transferencia', 'efectivo', 'cheque']:
        raise ValueError("El tipo de pago proporcionado no es válido.")
    
    """Verificación opcional del campo descripción, si se proporciona, que no sea demasiado largo."""
    if 'descripcion' in data and len(data['descripcion']) > 255:
        raise ValueError("El campo 'descripción' no puede superar los 255 caracteres.")


"""Validación de los datos ingresados para eliminar un pago."""
def validar_eliminar_pago(pago_id):
    
    """Verificación que el pago existe."""
    pago = Pago.query.get(pago_id)
    if not pago:
        raise ValueError("El pago no existe.")