from flask import Blueprint, render_template, request, url_for, redirect, flash, jsonify, session
from src.core.horses.services.services import (
    crear_caballo, obtener_caballos, obtener_caballo_id, actualizar_caballo, eliminar_caballo
)
from src.core.users.decorators.decorators import tiene_permiso
from src.core.horses.validations.validations import validar_caballo
from src.core.users.services.services import obtener_permisos_usuario, es_system_admin

bp_caballos = Blueprint('caballos', __name__, url_prefix='/caballos')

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
        eliminar_caballo(id)
        flash("Caballo eliminado correctamente", "success")
    except Exception as e:
        flash(f"Error al eliminar el caballo: {e}", "danger")
    return redirect(url_for("caballos.listar_caballos"))