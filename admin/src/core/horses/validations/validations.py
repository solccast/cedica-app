from datetime import datetime

def validar_caballo(data):
    if not data.get('nombre'):
        raise ValueError("El campo 'nombre' no puede estar vacío.")
    
    if 'fecha_nacimiento' in data and data['fecha_nacimiento']:
        try:
            fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d')
            if fecha_nacimiento >= datetime.now():
                raise ValueError("La fecha de nacimiento no puede ser futura.")
        except ValueError:
            raise ValueError("El campo 'fecha_nacimiento' debe tener formato AAAA-MM-DD.")
    
    if 'fecha_ingreso' in data:
        try:
            datetime.strptime(data['fecha_ingreso'], '%Y-%m-%d')
        except ValueError:
            raise ValueError("El campo 'fecha_ingreso' debe tener formato AAAA-MM-DD.")
        
    if 'genero' in data and data['genero'] not in ['Macho', 'Hembra']:
        raise ValueError("El campo 'genero' debe ser 'Macho' o 'Hembra'.")
    
    if 'fecha_nacimiento' in data and 'fecha_ingreso' in data:
        fecha_nacimiento = datetime.strptime(data['fecha_nacimiento'], '%Y-%m-%d')
        fecha_ingreso = datetime.strptime(data['fecha_ingreso'], '%Y-%m-%d')
        if fecha_ingreso <= fecha_nacimiento:
            raise ValueError("La fecha de ingreso debe ser posterior a la fecha de nacimiento.")