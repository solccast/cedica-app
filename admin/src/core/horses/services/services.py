from src.core.database import db
from src.core.horses.models.horse import Caballo
from src.core.horses.validations.validations import validar_caballo

def obtener_caballos(filtros):
    try:
        query = db.session.query(Caballo)

        if filtros.get('nombre'):
            query = query.filter(Caballo.nombre.ilike(f"%{filtros['nombre']}%"))

        if filtros.get('tipo_actividad'):
            query = query.filter(Caballo.actividad_asignada == filtros['tipo_actividad'])

        if filtros.get('ordenar_por') == 'nombre':
            orden = filtros.get('orden', 'asc')
            query = query.order_by(Caballo.nombre.desc() if orden == 'desc' else Caballo.nombre.asc())

        return query  # Devuelve la query sin ejecutar en teoria
    except Exception as e:
        print(f"Error en la consulta: {e}")
        raise

def crear_caballo(**data):
    
    validar_caballo(data)
    nuevo_caballo = Caballo(**data)
    db.session.add(nuevo_caballo)
    db.session.commit()

def obtener_caballo_id(caballo_id):
    return Caballo.query.get(caballo_id)

def actualizar_caballo(caballo_id, data):
    validar_caballo(data)
    caballo = Caballo.query.get(caballo_id)
    for key, value in data.items():
        setattr(caballo, key, value)
    db.session.commit()

def eliminar_caballo(caballo_id):
    caballo = Caballo.query.get(caballo_id)
    if not caballo:
        raise ValueError("El caballo no existe.")
    db.session.delete(caballo)
    db.session.commit()


def get_caballos():
    return db.session.query(Caballo).all()