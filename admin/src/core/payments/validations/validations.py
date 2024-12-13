from datetime import datetime
from src.core.database import db
from src.core.payments.models.pay import Pago, TipoPago
from src.core import equipo
from src.core.cobros.validations.validations import validar_fecha_pago

def validar_tipo_pago(tipo_pago):
    """Validación del tipo de pago."""
    if not tipo_pago:
        raise ValueError("El tipo de pago no puede estar vacío.")
    if not hasattr(TipoPago, tipo_pago):
        raise ValueError("El tipo de pago no es válido.")
    

def validar_fecha(fecha):
    """Validación de la fecha."""
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
    except ValueError:
        raise ValueError("El campo 'fecha' debe ser una fecha válida en formato AAAA-MM-DD.")


def validar_fecha_pay(date_str):
    """Validación de la fecha."""
    try:
        input_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("El formato de la fecha debe ser 'YYYY-MM-DD'.")

    today = datetime.now().date()
    if input_date > today:
        raise ValueError(f"La fecha {date_str} es futura respecto a hoy ({today}).")
    

def verificar_tipo_beneficiario(data):
    """ 
    Verificación del tipo de pago y del beneficiario si corresponde.
    """
    data['tipo_pago'] = TipoPago[data['tipo_pago']]
    if data['tipo_pago'] == TipoPago.HONORARIOS:
        # Verificar que el beneficiario existe
        if not data['beneficiario']:
            raise ValueError("El campo 'beneficiario' para los honorarios no puede estar vacío.")
        if not data['beneficiario'].isdigit() :
            raise ValueError("El campo 'beneficiario' debe recibir un identificador númerico de miembro.") 
        
        beneficiario = equipo.find_miembro_by_id(data['beneficiario'])
        if not beneficiario:
            raise ValueError("El beneficiario no existe.")
        # Asignar el objeto Miembro al campo beneficiario
        if not equipo.miembro_disponible_para_pago(beneficiario):
            raise ValueError("El miembro seleccionado no está disponible para recibir pagos.")
        
        data['beneficiario'] = beneficiario
    else:
        data['beneficiario'] = None

    return data


"""Validación de los datos ingresados para registrar un pago."""
def validar_registro_pago(data):
    """
    Validación de los datos ingresados para registrar un pago.
    """
    # Verificar que los campos obligatorios no estén vacíos
    for campo in ['monto', 'fecha_pago', 'tipo_pago', 'descripcion']:
        if not data.get(campo):
            raise ValueError(f"El campo {campo} no puede estar vacío.")
    
    # Verificar que el monto sea un número positivo
    try:
        monto = float(data['monto'])  # Convertir el valor a número flotante
        if monto <= 0:
            raise ValueError("El campo 'monto' debe ser un número positivo.")
    except ValueError:
        raise ValueError("El campo 'monto' debe ser un número válido.")
    
    # Verificar que la fecha de pago sea válida
    validar_fecha_pay(data['fecha_pago'])
    # Verificar que el tipo de pago sea uno de los permitidos
    validar_tipo_pago(data['tipo_pago'])

    # Validar la longitud de la descripción
    if 'descripcion' in data and len(data['descripcion']) > 255:
        raise ValueError("El campo 'descripción' no puede superar los 255 caracteres.")

    data = verificar_tipo_beneficiario(data)

    return data


def validar_actualizar_pago(data, pago):
    """Validación de los datos ingresados para actualizar un pago."""
    if not pago:
        raise ValueError("El pago no existe.")
    
    """Verificación que los campos beneficiario, monto, fecha_pago y tipo_pago no sean vacíos en caso de que se reciban."""
    for campo in ['monto', 'fecha_pago', 'tipo_pago', 'descripcion']:
        if campo in data and not data[campo]:
            raise ValueError(f"El campo {campo} no puede estar vacío.")
    
    """Verificación que el monto, si se proporciona, sea un número positivo."""
    try:
        monto = float(data['monto'])  # Convertir el valor a número flotante
        if monto <= 0:
            raise ValueError("El campo 'monto' debe ser un número positivo.")
    except ValueError:
        raise ValueError("El campo 'monto' debe ser un número válido.")
    
    validar_tipo_pago(data['tipo_pago'])
    validar_fecha_pay(data['fecha_pago'])

    """Verificación opcional del campo descripción, si se proporciona, que no sea demasiado largo."""
    if 'descripcion' in data and len(data['descripcion']) > 255:
        raise ValueError("El campo 'descripción' no puede superar los 255 caracteres.")
    
    data = verificar_tipo_beneficiario(data)

    return data 


"""Validación de los datos ingresados para eliminar un pago."""
def validar_eliminar_pago(pago):
    """Verificación que el pago existe."""
    if not pago:
        raise ValueError("El pago no existe.")
