from datetime import datetime

def validar_caballo(data):
    if not data.get('nombre'):
        raise ValueError("El campo 'nombre' no puede estar vacío.")
    if 'fecha_ingreso' in data:
        try:
            datetime.strptime(data['fecha_ingreso'], '%Y-%m-%d')
        except ValueError:
            raise ValueError("El campo 'fecha_ingreso' debe tener formato AAAA-MM-DD.")
    if 'genero' in data and data['genero'] not in ['Macho', 'Hembra']:
        raise ValueError("El campo 'genero' debe ser 'Macho' o 'Hembra'.")