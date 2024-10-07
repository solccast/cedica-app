from src.core.users.models.usuario import Usuario

def validar_crear_cobro(data):

    """Verificación de que el campo medio_pago no esté vacío y sea válido."""
    medios_de_pago_permitidos = ['Efectivo', 'Tarjeta de Crédito', 'Tarjeta de Débito', 'Transferencia Bancaria']
    if 'medio_pago' not in data or data['medio_pago'] not in medios_de_pago_permitidos:
        raise ValueError(f"El medio de pago debe ser uno de los siguientes: {', '.join(medios_de_pago_permitidos)}.")

    """Verificación de que el monto no esté vacío y sea un número positivo."""
    if 'monto' not in data or not isinstance(data['monto'], (int, float)) or data['monto'] <= 0:
        raise ValueError("El monto debe ser un número positivo.")

    """Verificación de que el campo observaciones no esté vacío y sea una cadena de texto."""
    if 'observaciones' not in data or not isinstance(data['observaciones'], str):
        raise ValueError("El campo 'observaciones' debe ser una cadena de texto.")

    """Verificación de que el campo recibido_por_id no esté vacío y referencie a un usuario válido."""
    if 'recibido_por_id' not in data or not Usuario.query.get(data['recibido_por_id']):
        raise ValueError("Debe seleccionar un miembro válido que recibe el dinero.")

    """Verificación de que el campo esta_al_dia no esté vacío y sea de tipo boolean."""
    if 'esta_al_dia' not in data or not isinstance(data['esta_al_dia'], bool):
        raise ValueError("El campo 'esta_al_dia' debe ser verdadero o falso.")