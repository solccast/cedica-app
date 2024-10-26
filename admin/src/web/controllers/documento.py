from flask import current_app
import io
from werkzeug.utils import secure_filename
from src.core.database import db
from src.core.horses.services.services import crear_documentacion
from src.core.horses.documentos.documento import Documento
from src.web.storage import storage
from src.web.config import config

def crear_documento_archivo(caballo_id, archivo, tipo_documento):
    """Crea un documento a partir de un archivo y lo sube a MinIO."""
    if archivo and archivo.filename.strip():
        
        nombre_archivo = secure_filename(archivo.filename)
        ruta_archivo = f"caballos/{nombre_archivo}"
        bucket = 'grupo12'
        
        # Leer el archivo completo
        file_data = archivo.read()
        file_size = len(file_data)

        # Subir a MinIO
        
        storage._client.put_object(
            bucket,
            ruta_archivo,
            io.BytesIO(file_data),
            file_size,
            content_type=archivo.mimetype
        )

        # Generar la URL del archivo en MinIO
        minio_server = current_app.config.get("MINIO_SERVER")
        url = f"http://{minio_server}/{bucket}/{ruta_archivo}"

        # Crear entrada de documentación en la base de datos
        crear_documentacion(
            caballo_id=caballo_id,
            tipo=tipo_documento,
            url=url,
            nombre_archivo=nombre_archivo,
            tipo_archivo=archivo.mimetype
        )
        
        


def crear_documento_enlace(caballo_id, url_externa, tipo_documento):
    """Crea un documento a partir de un enlace externo."""
    if url_externa and tipo_documento:
        crear_documentacion(
            caballo_id=caballo_id,
            tipo=tipo_documento,
            url=url_externa
        )
        