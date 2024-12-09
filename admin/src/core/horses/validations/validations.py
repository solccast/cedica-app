from datetime import datetime

def validar_caballo(data):
    # Validar el campo 'nombre'
    if not data.get('nombre'):
        raise ValueError("El campo 'nombre' no puede estar vacío.")
    if len(data['nombre']) > 100:
        raise ValueError("El campo 'nombre' no puede exceder 100 caracteres.")
    
    # Validar el campo 'raza'
    if 'raza' in data and data['raza'] and len(data['raza']) > 50:
        raise ValueError("El campo 'raza' no puede exceder 50 caracteres.")
    
    # Validar el campo 'pelaje'
    if 'pelaje' in data and data['pelaje'] and len(data['pelaje']) > 50:
        raise ValueError("El campo 'pelaje' no puede exceder 50 caracteres.")
    
    # Validar el campo 'ubicacion_asignada'
    if 'ubicacion_asignada' in data and data['ubicacion_asignada'] and len(data['ubicacion_asignada']) > 255:
        raise ValueError("El campo 'ubicacion_asignada' no puede exceder 255 caracteres.")
    
    # Validar el campo 'fecha_nacimiento'
    if 'fecha_nacimiento' in data and data['fecha_nacimiento']:
        try:
            fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d')
            if fecha_nacimiento >= datetime.now():
                raise ValueError("La fecha de nacimiento no puede ser futura.")
        except ValueError:
            raise ValueError("El campo 'fecha_nacimiento' debe tener formato AAAA-MM-DD.")
    
    # Validar el campo 'fecha_ingreso'
    if 'fecha_ingreso' in data and data['fecha_ingreso']:
        try:
            fecha_ingreso = datetime.strptime(data['fecha_ingreso'], '%Y-%m-%d')
            if 'fecha_nacimiento' in data and data['fecha_nacimiento']:
                fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d')
                if fecha_ingreso <= fecha_nacimiento:
                    raise ValueError("La fecha de ingreso debe ser posterior a la fecha de nacimiento.")
        except ValueError:
            raise ValueError("El campo 'fecha_ingreso' debe tener formato AAAA-MM-DD.")
    
    # Validar el campo 'genero'
    if 'genero' in data and data['genero'] not in ['Macho', 'Hembra']:
        raise ValueError("El campo 'genero' debe ser 'Macho' o 'Hembra'.")