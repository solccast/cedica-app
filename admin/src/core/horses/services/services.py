from src.core.database import db
from src.core.horses.models.horse import Caballo
from src.core.horses.validations.validations import validar_caballo
from src.core.horses.documentos.documento import Documento
from datetime import datetime
from src.core import constants
from src.web.storage import storage
from sqlalchemy import func

def obtener_caballos(filtros, page=1, per_page=10):
    """Devuelve una lista paginada de caballos según los filtros."""
    try:
        query = db.session.query(Caballo)

        # Aplicar filtros
        if filtros.get('nombre'):
            query = query.filter(Caballo.nombre.ilike(f"%{filtros['nombre']}%"))

        if filtros.get('tipo_actividad'):
            query = query.filter(Caballo.actividad_asignada == filtros['tipo_actividad'])

        # Ordenar resultados
        if filtros.get('ordenar_por') == 'nombre':
            orden = filtros.get('orden', 'asc')
            query = query.order_by(Caballo.nombre.desc() if orden == 'desc' else Caballo.nombre.asc())

        # Retornar los resultados paginados
        return query.paginate(page=page, per_page=per_page, error_out=False)
    except Exception as e:
        raise

def crear_caballo(data):
    validar_caballo(data)
    nuevo_caballo = Caballo(**data)
    db.session.add(nuevo_caballo)
    db.session.commit()

    return nuevo_caballo

def obtener_caballo_id(caballo_id):
    return Caballo.query.get(caballo_id)

def actualizar_caballo(caballo, data):
    validar_caballo(data)
    for key, value in data.items():
        setattr(caballo, key, value)
    db.session.commit()

def eliminar_caballo(caballo):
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

def filtrar_documentos_caballo(caballo, nombre=None, tipo_documento=None, page_num=1):
    """
    Filtra los documentos asociados a un caballo según el nombre o el tipo de documento.

    :param caballo: Instancia del modelo Horse
    :param nombre: Nombre o parte del nombre del documento (opcional)
    :param tipo_documento: Tipo del documento (opcional)
    :return: Lista de documentos filtrados
    """
    query = caballo.documentos_caballos  # Relación con documentos

    if nombre:
        query = query.filter(
            Documento.nombre_archivo.ilike(f"%{nombre}%") | Documento.url_externa.ilike(f"%{nombre}%")
        )
    
    if tipo_documento:
        query = query.filter_by(tipo_documento=tipo_documento)
    
    return query.paginate(page=page_num, per_page=constants.PER_PAGE, error_out=False)


def eliminar_documento_caballo(doc_id):
    """
    Elimina un documento de un caballo, eliminando el archivo de MinIO si corresponde
    y eliminando el registro de la base de datos.

    :param doc_id: ID del documento a eliminar
    """
    documento = Documento.query.get(doc_id)
    if not documento:
        raise ValueError("Documento no encontrado.")

    if documento.nombre_archivo:
        # Intenta eliminar el archivo de MinIO si existe
        try:
            bucket = 'grupo12'
            storage._client.remove_object(bucket, f"caballos/{documento.nombre_archivo}")
        except Exception as e:
            raise Exception(f"Error al eliminar el archivo de MinIO: {e}")

    # Elimina el documento de la base de datos
    db.session.delete(documento)
    db.session.commit()


def get_caballos():
    return db.session.query(Caballo).all()


#Función relacionada al módulo de estadísticas
def count_total_horses():
    """Retorna el total de usuarios registrados."""
    return db.session.query(func.count(Caballo.id)).scalar()