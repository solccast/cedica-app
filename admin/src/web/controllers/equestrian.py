from flask import Blueprint, render_template, request, url_for, redirect, flash, jsonify, session, send_file
from src.core.horses.services.services import (
    crear_caballo, obtener_caballos, obtener_caballo_id, actualizar_caballo, eliminar_caballo
)
from src.core.users.decorators.decorators import tiene_permiso
from src.core.horses.validations.validations import validar_caballo
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin
from werkzeug.utils import secure_filename
import io
from src.web.storage import storage  # Importa tu configuración de MinIO
from src.core.database import db
from src.core.horses.documentos.documento import Documento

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
        archivo = storage.client.get_object(bucket, f"caballos/{nombre_archivo}")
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
    query = caballo.documentos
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
        validar_caballo(caballo_data)
        crear_caballo(caballo_data)
        flash("Caballo creado correctamente", "success")
        return redirect(url_for("caballos.listar_caballos"))
    except ValueError as e:
        # Capturar errores de validación
        flash(f"Error al crear el caballo: {e}", "danger")
        return render_template('caballos/form_caballo.html', caballo=caballo_data)
    except Exception as e:
        flash(f"Error al crear el caballo: {e}", "danger")
        return render_template('caballos/form_caballo.html')
    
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
    return render_template('caballos/form_caballo.html', caballo=caballo, permisos=permisos, system_admin=system_admin)

@bp_caballos.post('/<int:id>/editar')
@tiene_permiso('ecuestre_update')
def editar_caballo_post(id):
    caballo_data = {
        "nombre": request.form.get("nombre"),
        "fecha_nacimiento": request.form.get("fecha_nacimiento"),
        "genero": request.form.get("genero"),
        "raza": request.form.get("raza"),
        "pelaje": request.form.get("pelaje"),
        "tipo_adquisicion": request.form.get("tipo_adquisicion"),
        "fecha_ingreso": request.form.get("fecha_ingreso"),
        "ubicacion_asignada": request.form.get("ubicacion_asignada"),
        "entrenadores": request.form.get("entrenadores"),
        "actividades_asignadas": request.form.get("actividades_asignadas")
    }
    try:
        validar_caballo(caballo_data)
        actualizar_caballo(id, caballo_data)
        flash("Caballo actualizado correctamente", "success")
        return redirect(url_for("caballos.detalle_caballo", id=id))
    except ValueError as e:
        # Capturar errores de validación
        flash(f"Error al actualizar el caballo: {e}", "danger")
        return render_template('caballos/form_caballo.html', caballo=caballo_data)
    except Exception as e:
        flash(f"Error al actualizar el caballo: {e}", "danger")
        return render_template('caballos/form_caballo.html', caballo=caballo_data)

# Ruta para eliminar un caballo
@bp_caballos.post('/<int:id>/eliminar')
@tiene_permiso('ecuestre_destroy')
def eliminar_caballo_post(id):
    try:
        caballo = obtener_caballo_id(id)
        
        # Eliminar los archivos de MinIO asociados a los documentos del caballo
        for documento in caballo.documentos:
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