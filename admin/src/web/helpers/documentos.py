from os import fstat
from datetime import timedelta
from src.core import documentos as documents
from urllib.parse import quote
from minio.error import S3Error
from flask import request, request, flash, current_app
from ulid import ULID


def documents_form(id_for_amazon=None):
    """Datos de Selects utilizados en template o filtrado"""
    return {
    "tipo_documento": documents.get_tipos_de_documentos(),
    "seeker_filters": ["Titulo", "Tipo", "Fecha de Subida"],
    "amazon_id": id_for_amazon
    }


def procesar_enlace(enlace: str):
    """ 
    Codifica el enlace ingresado manejando los caracteres de escape necesarios.
    """
    # Codificar el enlace para manejar caracteres especiales
    enlace_codificado = quote(enlace, safe=":/?#[]@!$&'()*+,;=%")
    return enlace_codificado


def list_documents(num_page):
    return documents.list_documents(num_page=num_page)


def filter_by(nombre, num_page, tipo, orden):
    """Invoca función de ordenación dependiendo los params. del filtro"""
    filtered = documents.filtrar_por_tipo(tipo=tipo, valor=nombre, num_page=num_page, orden=orden)
    return filtered


def valid_extension(file):
    """Chequea si la extensión del archivo es la permitida"""
    allowed_extensions = ['pdf', 'doc', 'xls', 'jpeg', 'jpg']
    extension = file.filename.rsplit('.', 1)[1].lower() if '.' in file.filename else ''
    return extension in allowed_extensions


def validar_datos_documento():
    """Valida los datos del formulario antes de procesarlos."""
    es_doc = request.form.get("es_enlace") is None
    file = request.files.get("file")
    tipo = request.form.get("tipo")
    if tipo not in documents.get_tipos_de_documentos():
        flash("El tipo del doc/enlace debe ser uno de los disponibles en el lista.", "warning")
        raise
    if es_doc:
        titulo = request.form.get("title")
        if not titulo:
            flash("Debe ingresar un titulo para el documento", "warning")
            raise
        elif len(titulo) > 100:
            flash("El titulo ingresado no debe superar los 100 caracteres.", "warning")
            raise
        if not file:
            flash("Debe cargarse un documento.", "warning")
            raise
        if tipo not in documents.get_tipos_de_documentos():
            flash("El tipo del archivo debe ser uno de los disponibles en el lista.", "warning")
            raise
        if not valid_extension(file):
            flash("Las extensiones permitidas son: xls, doc, jpg, jpeg y pdf.", "warning")
            raise
        try:
            validar_tamaño_documento(files=request.files) # Manejado en el controlador
        except ValueError as e:
            raise e
    else:
        link = request.form.get("enlace")
        if not link:
            flash("Debe ingresar un enlace.", "warning")
            raise
        if len(link) > 300:
            flash("El enlace ingresado no debe superar los 300 caracteres.", "warning")
            raise
             


def get_data_by_document(amazon_id):
    """Obtiene los datos del formulario para crear/editar documentos asociados a amazonas."""
    es_doc = request.form.get("es_enlace") is None
    validar_datos_documento() 
    return {
        "titulo": request.form.get("title"),
        "tipo": request.form.get("tipo"),
        "es_enlace": not es_doc,
        "amazona_id": amazon_id,
        "path_to_doc": guardar_en_minio() if es_doc else procesar_enlace(request.form.get("enlace"))
    }


def guardar_en_minio():
    document_path = None
    try:
        file = request.files.get("file")
        if file:
            document_path = guardar_documento(file, modulo="amazonas_docs")
    except Exception as e:
        flash(f"Error al intentar guardar el documento.", "warning")
    return document_path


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
        return url_firmada
    except Exception as err:
        return None


def almacenar_documentos(files:dict, file_keys:list, modulo: str):
    """Almacena los documentos en el storage de Minio. Recibe un diccionario con los archivos, las claves de los mismos y el nombre del módulo"""

    client = current_app.storage._client

    documentos_url = {}
    ULID()

    # Procesar los archivos subidos según las claves proporcionadas
    for file_key in file_keys:
        if file_key in files:
            file = files[file_key]
            if file.filename != "":
                client = current_app.storage._client
                new_name = f"{modulo}/{ULID()}-{file.filename}" #Generación de un nombre único para los documentos
                size = fstat(file.fileno()).st_size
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
            "grupo12", new_name, file, size, content_type=file.content_type
        )
    except Exception as e:
        raise Exception(f"Error al subir el archivo: {str(e)}")
    
    return new_name


def check_not_change_doc(document, id):
    file = None
    file = request.files.get('file')  # Obtén el archivo
    es_doc = not document.es_enlace  # Obtén el archivo
    tipo = request.form.get("tipo")
    titulo = request.form.get("title")
    if es_doc and not file:
        if tipo not in documents.get_tipos_de_documentos():
            flash("El tipo del doc/enlace debe ser uno de los disponibles en el lista.", "warning")
            raise
        elif len(titulo) > 100:
            flash("El titulo del doc no puede ser mayor a 100 caracteres.", "warning")
            raise
        return update_without_change_default_doc(doc=document, id=id)
    
    return None


def update_without_change_default_doc(doc, id):
    kwargs = {
        "id": id,
        "titulo": request.form.get("title") if request.form.get("title") != None else doc.titulo,
        "tipo": request.form.get("tipo") if request.form.get("tipo") != None else doc.tipo,
        "es_enlace": doc.es_enlace,
        "amazona_id": doc.amazona_id,
        "path_to_doc": doc.path_to_doc,
        "fecha_subida": doc.fecha_subida.strftime('%Y-%m-%d %H:%M:%S') if doc.fecha_subida else None
    }
    return documents.update_document(**kwargs)


def borrar_documento(path_to_doc: str):
    """Borra un documento existente en MinIO dado su path."""
    client = current_app.storage._client
    try:
        client.remove_object('grupo12',path_to_doc)
    except S3Error:
        flash("En caso de no haberse eliminado el documento intente nuevamente en unos minutos.")
    except Exception:
        flash(f"Error al intentar eliminar el documento.", "warning")


def validar_tamaño_documento(files, max_size=10 * 1024 * 1024):  # 10 MB en bytes
    """
    Valida que el tamaño de los archivos subidos no exceda el límite permitido.
    """
    for file in files.values():  # Itera sobre todos los archivos subidos
        if file and fstat(file.fileno()).st_size > max_size:
            raise ValueError("El tamaño del archivo excede el límite permitido.")
    return True


def eliminar_documentos_previos(miembro, documentos_url, claves_documentos):
    """
    Elimina los documentos previos de un miembro si se han subido nuevos.
    
    Args:
        miembro (object): El miembro actual, con las URLs de los documentos existentes.
        documentos_url (dict): Diccionario con las URLs de los nuevos documentos.
        claves_documentos (list): Lista de claves que representan los tipos de documentos (e.g., ["titulo", "copia_dni", "cv_actualizado"]).
    """
    for clave in claves_documentos:
        nuevo_documento = documentos_url.get(clave)
        documento_anterior = getattr(miembro, f"{clave}_url", None)
        if nuevo_documento and documento_anterior:
            borrar_documento(documento_anterior)