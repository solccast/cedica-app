from src.core.database import db
from src.core.horses.models.horse import Caballo
from src.core.horses.validations.validations import validar_caballo
from src.core.horses.documentos.documento import Documento
from datetime import datetime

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

def crear_caballo(data):
    
    validar_caballo(data)
    nuevo_caballo = Caballo(**data)
    db.session.add(nuevo_caballo)
    db.session.commit()
    return nuevo_caballo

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

def crear_documentacion(caballo_id, tipo, url, nombre_archivo=None, tipo_archivo=None):
    """
    Crea un registro de documentación para un caballo.
    
    :param caballo_id: ID del caballo al que está asociado el documento
    :param tipo: Tipo de documento (Ficha General, Planificación, etc.)
    :param url: Enlace al archivo o enlace externo
    :param nombre_archivo: Nombre del archivo (solo para archivos subidos)
    :param tipo_archivo: Tipo MIME del archivo (opcional, útil para archivos subidos)
    """
    
    # Determinar si es un archivo subido o un enlace externo
    if nombre_archivo:
        nuevo_documento = Documento(
            id_caballo=caballo_id,
            tipo_documento=tipo,
            url=url,  # La URL generada para el archivo en MinIO
            nombre_archivo=nombre_archivo,  # Nombre del archivo
            tipo_archivo=tipo_archivo,  
            fecha_carga=datetime.now()
        )
    else:
        # Si no hay nombre de archivo, es un enlace externo
        nuevo_documento = Documento(
            id_caballo=caballo_id,
            tipo_documento=tipo,
            url_externa=url,  # URL externa
            fecha_carga=datetime.now()
        )
    
    db.session.add(nuevo_documento)
    db.session.commit()
    return nuevo_documento

def get_caballos():
    return db.session.query(Caballo).all()