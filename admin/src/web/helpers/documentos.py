from os import fstat
from datetime import timedelta
from flask import request, flash
from flask import current_app
from ulid import ULID
from src.core.models import documentos as documents
from src.web.storage import client 

def documents_form(id_for_amazon=None):
    # Obtengo datos de Selects.
    return {
    "tipo_documento": ["entrevista", "evaluación", "planificaciones", "evolución", "crónicas", "documental"],
    "seeker_options": ["Titulo", "Fecha de Subida", "Tipo"],
    "amazona_id": id_for_amazon
    }


def list_documents(num_page):
    return documents.list_documents(num_page=num_page, per_page=5)


def filter_by(nombre, num_page, per_page, tipo, orden):
    filtered = documents.buscar_por_tipo(tipo=tipo, valor=nombre, num_page=num_page, per_page=per_page, orden=orden)
    return filtered


def filtros_validos(category, order):
    validated = True
    if category == "Seleccionar tipo":
        validated = False
        flash("Debe seleccionar un criterio disponible")
    elif (order !='asc' and order != 'desc'):
        flash("No se ingresó un órden válido")
        validated=False
    return validated


def validate_extension():
    return {'pdf', 'doc', 'xls', 'jpeg'}


def get_data_by_document():
    return {    #Columna de la derecha referencia al name de cada atr. del form
    "titulo": request.form.get("title"),
    "tipo": request.form.get("tipo"),
    "enlace": request.form.get("es_enlace") != None,
    "amazona_id": request.form.get("amazona_id"),
    }

def valid_data(d):
    return lambda d: all(valor not in [None, '', [], {}] for valor in d.values())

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
        print(url_firmada)
        return url_firmada
    except Exception as err:
         print(f"Error al generar URL firmada: {err}")
         return None


# def download_document(bucket, filename):
#     # Generar la URL firmada para el archivo en MinIO
#     url_firmada = generar_url_firmada(bucket, filename)
    
#     if url_firmada:
#         return redirect(url_firmada)
#     else:
#         return "Error al generar la URL firmada", 500


def almacenar_documentos(files:dict, file_keys:list, modulo: str):
    """
    
    Almacena los documentos en el storage de Minio. Recibe un diccionario con los archivos, las claves de los mismos y el nombre del módulo

    """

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
