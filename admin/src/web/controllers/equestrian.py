from flask import Blueprint, render_template, request, url_for, redirect, flash, jsonify, session, send_file, current_app
from src.core.horses.services.services import (
    crear_caballo, obtener_caballos, obtener_caballo_id, actualizar_caballo, eliminar_caballo, eliminar_documento_caballo, filtrar_documentos_caballo
)
from src.core.users.decorators.decorators import tiene_permiso
from src.core.horses.validations.validations import validar_caballo
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin
import io
from src.core.database import db
from src.core.horses.documentos.documento import Documento
from src.web.controllers.documento import crear_documento_archivo, crear_documento_enlace
from src.web.storage import storage
from src.core import constants

bp_caballos = Blueprint('caballos', __name__, url_prefix='/caballos')

EXTENSIONES_PERMITIDAS = {'pdf', 'doc', 'docx', 'xls', 'xlsx', 'jpeg', 'jpg'}

def archivo_permitido(nombre_archivo):
    return '.' in nombre_archivo and nombre_archivo.rsplit('.', 1)[1].lower() in EXTENSIONES_PERMITIDAS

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

    documentos = filtrar_documentos_caballo(caballo, nombre=nombre, tipo_documento=tipo_documento)

    return render_template('caballos/documentos_caballo.html', caballo=caballo, documentos=documentos)
    
# Ruta para listar todos los caballos
@bp_caballos.get('/')
@tiene_permiso('ecuestre_index')
def listar_caballos():
    page = request.args.get('page', 1, type=int)  # Página actual
    per_page = constants.PER_PAGE  # Número de caballos por página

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
        urls_externas = request.form.getlist('url_externa') # Obtener múltiples enlaces
        tipos_documento = request.form.getlist('tipo_documento')  # Obtener los tipos de documento correspondientes
        
        # Filtrar archivos válidos
        archivos_validos = [archivo for archivo in archivos if archivo and archivo.filename.strip()]
        # Verificar si se ha seleccionado al menos un archivo válido o un enlace externo
        if len(archivos_validos) == 0 and not any(urls_externas):
            flash('Debes proporcionar al menos un archivo o un enlace externo para la documentación.', 'danger')
            return render_template('caballos/form_caballo.html', caballo=caballo_data)
       # Subir los archivos a MinIO y asociarlos con el caballo
       # Proceso de los archivos primero
        for archivo, tipo_documento in zip(archivos, tipos_documento):
            if archivo and archivo.filename.strip() and archivo_permitido(archivo.filename):
                nombre_archivo = f"{nuevo_caballo.id}_{archivo.filename}"
                crear_documento_archivo(nuevo_caballo.id, archivo, tipo_documento, nombre_archivo)
        for url_externa, tipo_documento in zip(urls_externas, tipos_documento):
            if url_externa:  # Solo si hay un enlace externo
                crear_documento_enlace(nuevo_caballo.id, url_externa, tipo_documento)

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

        
        
       # Subir los archivos a MinIO y asociarlos con el caballo
       
        for archivo, tipo_documento in zip(archivos, tipos_documento):
            if archivo and archivo.filename.strip() and archivo_permitido(archivo.filename):
                crear_documento_archivo(caballo.id, archivo, tipo_documento)
        for url_externa, tipo_documento in zip(urls_externas, tipos_documento):
            if url_externa:  # Solo si hay un enlace externo
                crear_documento_enlace(caballo.id, url_externa, tipo_documento)

        flash("Caballo actualizado correctamente con su documentación.", "success")
        return redirect(url_for('caballos.detalle_caballo', id=id))

    except ValueError as e:
        flash(f"Error al actualizar el caballo: {e}", "danger")
        return render_template('caballos/editar_caballo.html', caballo=caballo)

    except Exception as e:
        flash(f"Error inesperado al actualizar el caballo: {e}", "danger")
        return render_template('caballos/editar_caballo.html', caballo=caballo)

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

@bp_caballos.post('/<int:id>/documento/<int:doc_id>/eliminar')
@tiene_permiso('ecuestre_update')
def eliminar_documento(id, doc_id):
    try:
        eliminar_documento_caballo(doc_id)
        flash('Documento eliminado correctamente', 'success')
    except ValueError as e:
        flash(f'Error al eliminar el documento: {e}', 'danger')
    except Exception as e:
        flash(f'Error inesperado al eliminar el documento: {e}', 'danger')
    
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
                    storage._client.remove_object('grupo12', f"caballos/{documento.nombre_archivo}")
                except Exception as e:
                    flash(f"Error al eliminar el archivo {documento.nombre_archivo} de MinIO: {e}", "danger")

        # Eliminar el caballo y sus documentos en cascada
        eliminar_caballo(id)
        flash("Caballo y sus documentos eliminados correctamente", "success")
    except Exception as e:
        flash(f"Error al eliminar el caballo: {e}", "danger")
    
    return redirect(url_for("caballos.listar_caballos"))