from asyncio import sleep
from minio.error import S3Error
from os import fstat
from datetime import timedelta
from flask import request
from flask import current_app
from flask import request, flash, redirect,current_app
from ulid import ULID
from src.core import documentos as documents
from src.web.storage import client 


def documents_form(id_for_amazon=None):
    """Datos de Selects utilizados en template o filtrado"""
    return {
    "tipo_documento": ["entrevista", "evaluación", "planificaciones", "evolución", "crónicas", "documental"],
    "seeker_filters": ["Titulo", "Fecha de Subida", "Tipo"],
    "amazona_id": id_for_amazon
    }


def list_documents(num_page):
    return documents.list_documents(num_page=num_page, per_page=5)


def filter_by(nombre, num_page, per_page, tipo, orden):
    """Invoca función de ordenación dependiendo los params. del filtro"""
    filtered = documents.buscar_por_tipo(tipo=tipo, valor=nombre, num_page=num_page, per_page=per_page, orden=orden)
    return filtered


def filtros_validos(category, order):
    """Chequea los filtros de seeker-documents"""
    validated = True
    if category == "Seleccionar tipo":
        validated = False
        flash("Debe seleccionar un criterio disponible")
    elif (order !='asc' and order != 'desc'):
        flash("No se ingresó un órden válido")
        validated=False
    return validated


def validate_extension(file):
    """Chequea si la extensión del archivo es la permitida"""
    allowed_extensions = {'pdf', 'doc', 'xls', 'jpeg'}
    extension = file.filename.rsplit('.', 1)[1].lower() if '.' in file.filename else ''
    return extension in allowed_extensions

def get_data_by_document():
    """Obtiene los datos del form. para crear/editar docs asociados a amazonas"""
    document_path = None
    try:    #Intento guardar doc en MinIO
        if not request.form.get("es_enlace"):
            document_path = guardar_documento(request.files.get("file"), modulo="public")
    except Exception as e:
        flash(f"No se pudo guardar el documento: {str(e)}")
    
    return {
        "titulo": request.form.get("title"),
        "tipo": request.form.get("tipo"),
        "es_enlace": request.form.get("es_enlace") == 'send',
        "enlace": request.form.get("enlace"),
        "amazona_id": request.form.get("amazona_id"),
        "path_to_doc": document_path
    }



def valid_data(d, file):
    return lambda d: all(valor not in [None, '', [], {}] for valor in d.values()) and validate_extension(file)

def generar_url_firmada(object_name, bucket_name="grupo12", expiration=timedelta(minutes=15)):
    """
     Genera una URL firmada para descargar un archivo de MinIO.
    
     :param bucket_name: El nombre del bucket donde está el archivo
     :param object_name: El nombre del archivo (objeto) en el bucket
     :param expiration: Tiempo de validez de la URL firmada (timedelta)
     :return: URL firmada para descargar el archivo
    """
    try:
        # Generar URL firmada para el objeto en MinIO
        client = current_app.storage._client
        url_firmada = client.presigned_get_object(bucket_name, object_name, expires=expiration)
        print(f"URL firmada generada: {url_firmada}")
        return url_firmada
    except Exception as err:
        print(f"Error al generar URL firmada: {err}")
        return None


def download_document(doc_id):
    """Redirige a una URL firmada para descargar el documento desde MinIO.
    :param doc_id: ID del documento en la base de datos
    """
    # Obtener el documento desde la base de datos
    document = documents.find_document_by_id(doc_id)
    if not document:
        return "Documento no encontrado", 404

    # Generar la URL firmada para el archivo en MinIO
    url_firmada = generar_url_firmada(document.path_to_doc)

    if url_firmada:
        return redirect(url_firmada)  # Redirige a la URL firmada para descarga
    else:
        return "Error al generar la URL firmada", 500



def almacenar_documentos(files:dict, file_keys:list, modulo: str):
    """Almacena los documentos en el storage de Minio. Recibe un diccionario con los archivos, las claves de los mismos y el nombre del módulo"""

    client = current_app.storage._client

    documentos_url = {}
    ULID()

    # Procesar los archivos subidos según las claves proporcionadas
    for file_key in file_keys:
        if file_key in request.files:
            file = request.files[file_key]
            if file.filename != "":
                client = current_app.storage._client
                new_name = f"{modulo}/{ULID()}-{file.filename}" #Generación de un nombre único para los documentos
                size = fstat(file.fileno()).st_size

                print(size)
                # Subir el archivo al almacenamiento
                res = client.put_object(
                    "grupo12",
                    new_name,
                    file,
                    size,
                    file.content_type,
                )
                # Guardar la URL del archivo subido
                documentos_url[file_key] = new_name
                print(res.object_name + " subido correctamente a minio")

    return documentos_url


def guardar_documento(file, modulo: str):
    """Almacena un documento en el storage de MinIO."""
    if not file:
        raise ValueError("No se ha proporcionado un archivo.")

    client = current_app.storage._client
    ulid = ULID()  # Genera un ID único
    new_name = f"{modulo}/{ulid}-{file.filename}"
    
    try:
        size = fstat(file.fileno()).st_size
        res = client.put_object(
            "grupo-12", new_name, file, size, content_type=file.content_type
        )
        print(f"{res.object_name} subido correctamente a MinIO")
    except Exception as e:
        raise Exception(f"Error al subir el archivo: {str(e)}")
    
    return new_name


def borrar_documento(path_to_doc: str):
    """Borra un documento existente en MinIO dado su path."""
    client = current_app.storage._client
    try:
        client.remove_object('grupo-12',path_to_doc)
        print(f"Documento {path_to_doc} eliminado correctamente.")
    except S3Error as e:
        print(f"S3 Error al eliminar el documento: {e}")
        raise
    except Exception as e:
        print(f"Error inesperado al eliminar el documento: {e}")
        raise


def validar_tamaño_documento(files, max_size=10 * 1024 * 1024):  # 10 MB en bytes
    """
    Valida que el tamaño de los archivos subidos no exceda el límite permitido.
    """
    for file in files.values():  # Itera sobre todos los archivos subidos
        if file and fstat(file.fileno()).st_size > max_size:
            raise ValueError("El tamaño del archivo excede el límite permitido.")
    return True
