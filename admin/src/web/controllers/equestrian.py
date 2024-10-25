from flask import Blueprint, render_template, request, url_for, redirect, flash, jsonify, session, send_file, current_app
from src.core.horses.services.services import (
    crear_caballo, obtener_caballos, obtener_caballo_id, actualizar_caballo, eliminar_caballo, crear_documentacion
)
from src.core.users.decorators.decorators import tiene_permiso
from src.core.horses.validations.validations import validar_caballo
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin
from werkzeug.utils import secure_filename
import io
from src.core.database import db
from src.core.horses.documentos.documento import Documento
from src.web.storage import storage
from src.web.config import config

bp_caballos = Blueprint('caballos', __name__, url_prefix='/caballos')

EXTENSIONES_PERMITIDAS = {'pdf', 'doc', 'docx', 'xls', 'xlsx', 'jpeg', 'jpg'}

def archivo_permitido(nombre_archivo):
    return '.' in nombre_archivo and nombre_archivo.rsplit('.', 1)[1].lower() in EXTENSIONES_PERMITIDAS

@bp_caballos.post('/<int:id>/subir_documento')
@tiene_permiso('ecuestre_create')
def subir_documento(id):
    caballo = obtener_caballo_id(id)
    
    if 'archivo' not in request.files and not request.form.get('url_externa'):
        flash('Debes seleccionar un archivo o proporcionar un enlace.')
        return redirect(request.url)
    
    archivo = request.files.get('archivo')
    url_externa = request.form.get('url_externa', None)
    
    try:
        if archivo and archivo_permitido(archivo.filename):
            # Guardar archivo en MinIO
            nombre_archivo = secure_filename(archivo.filename)
            bucket = 'grupo12'  # Acordarme de configurar aca el nombre del bucket de minio!!!!!!!!!!!!!
            ruta_archivo = f"caballos/{nombre_archivo}"
            
            # Subir archivo a MinIO
            storage.client.put_object(
                bucket,
                ruta_archivo,
                archivo.stream,
                archivo.content_length,
                content_type=archivo.mimetype
            )
            
            # Guardar el documento en la base de datos
            nuevo_documento = Documento(
                nombre_archivo=nombre_archivo,
                tipo_archivo=archivo.mimetype,
                id_caballo=caballo.id
            )
            db.session.add(nuevo_documento)
            db.session.commit()
            flash('¡Documento cargado con éxito!')
        
        elif url_externa:
            # Guardar un enlace externo
            nuevo_documento = Documento(
                url_externa=url_externa,
                id_caballo=caballo.id
            )
            db.session.add(nuevo_documento)
            db.session.commit()
            flash('¡Enlace de documento externo agregado con éxito!')
    except Exception as e:
        flash(f'Error al subir el documento: {str(e)}')
    
    return redirect(url_for('caballos.detalle_caballo', id=id))

@bp_caballos.get('/documento/<nombre_archivo>')
@tiene_permiso('ecuestre_show')
def descargar_documento(nombre_archivo):
    try:
        bucket = 'grupo12'
        archivo = storage._client.get_object(bucket, f"caballos/{nombre_archivo}")
        return send_file(
            io.BytesIO(archivo.read()),
            as_attachment=True,
            download_name=nombre_archivo
        )
    except Exception as e:
        flash(f"Error al descargar el archivo: {e}", "danger")
        return redirect(url_for('caballos.detalle_caballo', id=id))

@bp_caballos.get('/<int:id>/documentos')
@tiene_permiso('ecuestre_show')
def documentos_caballo(id):
    caballo = obtener_caballo_id(id)
    if not caballo:
        flash("Caballo no encontrado", "danger")
        return redirect(url_for('caballos.listar_caballos'))

    # Obtener los filtros
    nombre = request.args.get('nombre', '').strip()
    tipo_documento = request.args.get('tipo_documento', '').strip()

    # Filtrar los documentos según los parámetros proporcionados
    query = caballo.documentos_caballos
    if nombre:
        query = query.filter(Documento.nombre_archivo.ilike(f"%{nombre}%") | Documento.url_externa.ilike(f"%{nombre}%"))
    
    if tipo_documento:
        query = query.filter_by(tipo_documento=tipo_documento)

    documentos = query.all()

    

    return render_template('caballos/documentos_caballo.html', caballo=caballo, documentos=documentos)
    
# Ruta para listar todos los caballos
@bp_caballos.get('/')
@tiene_permiso('ecuestre_index')
def listar_caballos():
    page = request.args.get('page', 1, type=int)  # Página actual
    per_page = 5  # Número de caballos por página

    filtros = {
        'nombre': request.args.get('nombre', '').strip(),
        'tipo_actividad': request.args.get('tipo_actividad', '').strip(),
        'ordenar_por': 'nombre',
        'orden': request.args.get('orden', 'asc')
    }

    try:
        # Obtener la query filtrada y paginar los resultados
        query = obtener_caballos(filtros)
        caballos = query.paginate(page=page, per_page=per_page, error_out=False)

        email = session.get("user")
        permisos = obtener_permisos_usuario(email)
        system_admin = es_system_admin(email)
        return render_template(
            'caballos/list_caballos.html',
            caballos=caballos.items,
            pagination=caballos,
            permisos=permisos,
            system_admin=system_admin
        )
    except Exception as e:
        print(f"Error al listar caballos: {e}")
        return f"Error: {e}", 500

# Ruta para crear un nuevo caballo
@bp_caballos.get('/nuevo')
@tiene_permiso('ecuestre_create')
def nuevo_caballo():
    return render_template('caballos/form_caballo.html')

@bp_caballos.post('/nuevo')
@tiene_permiso('ecuestre_create')
def nuevo_caballo_post():
    # Recoger los datos del formulario
    caballo_data = {
        "nombre": request.form.get("nombre"),
        "fecha_nacimiento": request.form.get("fecha_nacimiento"),
        "genero": request.form.get("genero"),  
        "raza": request.form.get("raza"),
        "pelaje": request.form.get("pelaje"),
        "tipo_adquisicion": request.form.get("tipo_adquisicion"),
        "fecha_ingreso": request.form.get("fecha_ingreso"),
        "ubicacion_asignada": request.form.get("ubicacion_asignada"),
        "entrenadores": request.form.get("entrenadores").split(',') if request.form.get("entrenadores") else [],
        "actividad_asignada": request.form.get("actividad_asignada")
    }

    try:
        # Validar los datos del caballo
        validar_caballo(caballo_data)

        # Crear el nuevo caballo en la base de datos
        nuevo_caballo = crear_caballo(caballo_data)

        # Manejo de documentos (archivos) y enlaces externos
        archivos = request.files.getlist('archivo')  # Obtener múltiples archivos
        urls_externas = request.form.getlist('url_externa')  # Obtener múltiples enlaces
        tipos_documento = request.form.getlist('tipo_documento')  # Obtener los tipos de documento correspondientes

        # Filtrar archivos válidos
        archivos_validos = [archivo for archivo in archivos if archivo and archivo.filename.strip()]

        # Verificar si se ha seleccionado al menos un archivo válido o un enlace externo
        if len(archivos_validos) == 0 and not url_externa:
            flash('Debes proporcionar al menos un archivo o un enlace externo para la documentación.', 'danger')
            return render_template('caballos/form_caballo.html', caballo=caballo_data)

        # Subir los archivos a MinIO y asociarlos con el caballo
       # Proceso de los archivos primero
        for archivo, tipo_documento in zip(archivos, tipos_documento):
            if archivo and archivo.filename.strip() and archivo_permitido(archivo.filename):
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
                    caballo_id=nuevo_caballo.id,
                    tipo=tipo_documento,
                    url=url,
                    nombre_archivo=nombre_archivo,
                    tipo_archivo=archivo.mimetype
                )

        # Proceso de enlaces externos
        for url_externa, tipo_documento in zip(urls_externas, tipos_documento):
            if url_externa and tipo_documento:
                crear_documentacion(
                    caballo_id=nuevo_caballo.id,
                    tipo=tipo_documento,
                    url=url_externa
                )

        flash("Caballo creado correctamente con su documentación.", "success")
        return redirect(url_for("caballos.listar_caballos"))

    except ValueError as e:
        flash(f"Error al crear el caballo: {e}", "danger")
        return render_template('caballos/form_caballo.html', caballo=caballo_data)

    except Exception as e:
        flash(f"Error inesperado al crear el caballo: {e}", "danger")
        return render_template('caballos/form_caballo.html', caballo=caballo_data)
    
# Ruta para ver los detalles de un caballo específico
@bp_caballos.get('/<int:id>')
@tiene_permiso('ecuestre_show')
def detalle_caballo(id):
    caballo = obtener_caballo_id(id)
    if not caballo:
        flash("Caballo no encontrado", "danger")
        return redirect(url_for('caballos.listar_caballos'))
    
    email = session.get("user")
    permisos = obtener_permisos_usuario(email)
    system_admin = es_system_admin(email)
    return render_template('caballos/detalle_caballo.html', caballo=caballo, permisos=permisos, system_admin=system_admin)

# Ruta para editar un caballo existente
@bp_caballos.get('/<int:id>/editar')
@tiene_permiso('ecuestre_update')
def editar_caballo(id):
    caballo = obtener_caballo_id(id)
    if not caballo:
        flash("Caballo no encontrado", "danger")
        return redirect(url_for('caballos.listar_caballos'))
    
    email = session.get("user")
    permisos = obtener_permisos_usuario(email)
    system_admin = es_system_admin(email)
    return render_template('caballos/editar_caballo.html', caballo=caballo, permisos=permisos, system_admin=system_admin)

@bp_caballos.post('/<int:id>/editar')
@tiene_permiso('ecuestre_update')
def editar_caballo_post(id):
    caballo = obtener_caballo_id(id)
    if not caballo:
        flash("Caballo no encontrado", "danger")
        return redirect(url_for('caballos.listar_caballos'))

    caballo_data = {
        "nombre": request.form.get("nombre"),
        "fecha_nacimiento": request.form.get("fecha_nacimiento"),
        "genero": request.form.get("genero"),
        "raza": request.form.get("raza"),
        "pelaje": request.form.get("pelaje"),
        "tipo_adquisicion": request.form.get("tipo_adquisicion"),
        "fecha_ingreso": request.form.get("fecha_ingreso"),
        "ubicacion_asignada": request.form.get("ubicacion_asignada"),
        "entrenadores": request.form.get("entrenadores").split(',') if request.form.get("entrenadores") else [],
        "actividad_asignada": request.form.get("actividad_asignada")
    }

    try:
        # Actualizar datos del caballo
        actualizar_caballo(id, caballo_data)

        # Manejo de nuevos documentos o enlaces externos
        archivos = request.files.getlist('archivo')  # Obtener múltiples archivos
        urls_externas = request.form.getlist('url_externa')
        tipos_documento = request.form.getlist('tipo_documento')

        # Proceso de los archivos primero
        for archivo, tipo_documento in zip(archivos, tipos_documento):
            if archivo and archivo.filename.strip():  # Solo si hay archivo cargado
                if not tipo_documento:
                    flash("Debe seleccionar un tipo de documento para cada archivo cargado.", "danger")
                    return render_template('caballos/editar_caballo.html', caballo=caballo)
                
                # Subir el archivo a MinIO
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
                    caballo_id=caballo.id,
                    tipo=tipo_documento,
                    url=url,
                    nombre_archivo=nombre_archivo,
                    tipo_archivo=archivo.mimetype
                )

        # Proceso de enlaces externos
        for url_externa, tipo_documento in zip(urls_externas, tipos_documento):
            if url_externa:  # Solo si se proporciona un enlace externo
                if not tipo_documento:
                    flash("Debe seleccionar un tipo de documento para cada enlace externo.", "danger")
                    return render_template('caballos/editar_caballo.html', caballo=caballo)
                
                # Crear entrada de documentación para el enlace externo
                crear_documentacion(
                    caballo_id=caballo.id,
                    tipo=tipo_documento,
                    url=url_externa
                )

        flash("Caballo actualizado correctamente con su documentación.", "success")
        return redirect(url_for('caballos.detalle_caballo', id=id))

    except ValueError as e:
        flash(f"Error al actualizar el caballo: {e}", "danger")
        return render_template('caballos/editar_caballo.html', caballo=caballo)

    except Exception as e:
        flash(f"Error inesperado al actualizar el caballo: {e}", "danger")
        return render_template('caballos/editar_caballo.html', caballo=caballo)

@bp_caballos.post('/<int:id>/documento/<int:doc_id>/eliminar')
@tiene_permiso('ecuestre_update')
def eliminar_documento(id, doc_id):
    try:
        documento = Documento.query.get(doc_id)
        if documento.nombre_archivo:
            # Eliminar archivo de MinIO
            storage._client.remove_object('grupo12', f"caballos/{documento.nombre_archivo}")
        
        db.session.delete(documento)
        db.session.commit()
        flash('Documento eliminado correctamente', 'success')
    except Exception as e:
        flash(f'Error al eliminar el documento: {e}', 'danger')
    
    return redirect(url_for('caballos.editar_caballo', id=id))

# Ruta para eliminar un caballo
@bp_caballos.post('/<int:id>/eliminar')
@tiene_permiso('ecuestre_destroy')
def eliminar_caballo_post(id):
    try:
        caballo = obtener_caballo_id(id)
        
        # Eliminar los archivos de MinIO asociados a los documentos del caballo
        for documento in caballo.documentos_caballos:
            if documento.nombre_archivo:
                try:
                    storage.client.remove_object('grupo12', f"caballos/{documento.nombre_archivo}")
                except Exception as e:
                    flash(f"Error al eliminar el archivo {documento.nombre_archivo} de MinIO: {e}", "danger")

        # Eliminar el caballo y sus documentos en cascada
        eliminar_caballo(id)
        flash("Caballo y sus documentos eliminados correctamente", "success")
    except Exception as e:
        flash(f"Error al eliminar el caballo: {e}", "danger")
    
    return redirect(url_for("caballos.listar_caballos"))