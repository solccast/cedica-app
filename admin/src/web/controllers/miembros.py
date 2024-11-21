from flask import Blueprint, render_template, request, url_for, redirect, flash, session, jsonify
from src.core import equipo
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo.miembro import Condicion   
from src.core.equipo.miembro import Profesion
from src.core.users.services import services
from src.core.equipo import validations 
from src.core.users.decorators.decorators import tiene_permiso
from src.web.helpers import documentos

bp_miembros = Blueprint("miembros", __name__, url_prefix="/miembros")  

@bp_miembros.get("/ver/<int:id>")
@tiene_permiso("miembro_show")
def ver_miembro(id):
    """
    Retorna la vista de un miembro con sus datos
    """ 
    headers=["Datos", ""]
    miembro = equipo.find_miembro_by_id(id)

    if not miembro:
        flash("Miembro no encontrado", 'danger')
        return redirect(url_for("miembros.buscar_miembros"))
    
    detalle = ["Nombre", "Apellido", "DNI", "Email", "Domicilio", "Localidad", "Telefono", "Fecha de Inicio", "Fecha de Cese", "Contacto de Emergencia", "Profesion", "Puesto Laboral", "Obra Social", "Nro de Afiliado", "Condicion", "Activo"]
    email = session.get("user")
    permisos = services.obtener_permisos_usuario(email)
    system_admin = services.obtener_usuario_email(email).rol.nombre == "System Admin"
    return render_template("miembros/ver_miembro.html", miembro=miembro, headers=headers, detalle=detalle, permisos=permisos, system_admin=system_admin)


@bp_miembros.get("/crear")
@tiene_permiso("miembro_create")
def crear_miembro():
    """
    Ruta que retorna el formulario para crear un nuevo miembro
    """
    profesiones = Profesion
    puestos = PuestoLaboral
    condicion = Condicion

    usuario_actual = services.obtener_usuario_email(session.get("user"))
    system_admin = usuario_actual.rol.nombre == "System Admin"

    permisos = services.obtener_permisos_usuario(session.get("user"))
    queryparams = request.args.to_dict()
    return render_template("miembros/crear_usuario.html", 
                           profesiones=profesiones, 
                           condicion=condicion, 
                           puestos=puestos, 
                           miembro=None, 
                           permisos=permisos, 
                           **queryparams, 
                           system_admin=system_admin)


@bp_miembros.post("/crear")
@tiene_permiso("miembro_create")
def crear_miembro_post():
    """
    Crea un miembro con los datos del formulario y redirige a la lista de miembros
    Recibe:
    1. nombre: string.
    2. apellido: string.
    3. dni: string.
    4. email: string.
    5. domicilio: string.
    6. localidad: string.
    7. telefono: string.
    8. fecha_inicio: Date.
    9. fecha_cese: Date.
    10. nombre_contacto_emergencia: string.
    11. telefono_contacto_emergencia: string.
    12. puesto_laboral: string.
    13. profesion: string.
    14. obra_social: string.
    15. nro_afiliado: string.
    16. condicion: string.
    17. activo: boolean.
    18. titulo: file.
    19. copia_dni: file.
    20. cv_actualizado: file.
    """

    miembro_data = {
        "nombre": request.form.get("nombre"),
        "apellido": request.form.get("apellido"),
        "dni": request.form.get("dni"),
        "email": request.form.get("email"),
        "domicilio": request.form.get("domicilio"),
        "localidad": request.form.get("localidad"),
        "telefono": request.form.get("telefono"),
        "fecha_inicio": request.form.get("fecha_inicio"),
        "fecha_cese": validations.corregir_fecha(request.form.get("fecha_cese")),
        "nombre_contacto_emergencia": request.form.get("nombre_contacto_emergencia"),
        "telefono_contacto_emergencia": request.form.get("telefono_contacto_emergencia"),
        "puesto_laboral": request.form.get('puesto_laboral'),
        "profesion": request.form.get("profesion"),
        "obra_social": request.form.get("obra_social"),
        "nro_afiliado": request.form.get("nro_afiliado"),
        "condicion": request.form.get("condicion"),
        "activo": bool(request.form.get("activo")), # Convertir a booleano
    }
    
    try:
        validations.validar_crear_miembro(miembro_data)
        documentos.validar_tamaño_documento(request.files)
        miembro_data["puesto_laboral"] = PuestoLaboral[request.form.get('puesto_laboral')]
        miembro_data["profesion"] = Profesion[request.form.get("profesion")]
        miembro_data["condicion"] = Condicion[request.form.get("condicion")]
        try:
            documentos_url = documentos.almacenar_documentos(files=request.files, file_keys=equipo.archivos_esperados(), modulo="miembros")
            miembro_data["titulo_url"] = documentos_url.get("titulo")
            miembro_data["copia_dni_url"] = documentos_url.get("copia_dni")
            miembro_data["cv_actualizado_url"] = documentos_url.get("cv_actualizado")
        except Exception as error:
            flash(f"Error al subir los documentos. Intente más tarde.", "danger")
            return redirect(url_for("miembros.crear_miembro"))

        equipo.create_miembro(**miembro_data)
        flash("Miembro creado correctamente")
        return redirect(url_for("miembros.buscar_miembros"))
    except Exception as error:
        flash(f"{error}", "danger")
        return redirect(url_for("miembros.crear_miembro"))


@bp_miembros.get("/editar/<int:id>")
@tiene_permiso("miembro_update")
def editar_miembro(id):
    """
    Se recibe un id, se busca el miembro correspondiente y retorna el formulario para editar un miembro
    """
    profesiones = Profesion
    puestos = PuestoLaboral
    condicion = Condicion
    miembro = equipo.find_miembro_by_id(id)
    permisos = services.obtener_permisos_usuario(session.get("user"))
    usuario_actual=services.obtener_usuario_email(session.get("user"))
    system_admin = usuario_actual.rol.nombre == "System Admin"

    return render_template("miembros/crear_usuario.html", 
                            profesiones=profesiones, 
                            condicion=condicion, 
                            puestos=puestos, 
                            miembro=miembro, 
                            permisos=permisos, 
                            system_admin=system_admin)


@bp_miembros.post("/editar/<int:id>")
@tiene_permiso("miembro_update")
def editar_miembro_post(id):
    """
    Edita un miembro con los datos del formulario y redirige a la lista de miembros
    Recibe:
    1. id: integer.
    2. nombre: string.
    3. apellido: string.
    4. dni: string.
    5. email: string.
    6. domicilio: string.
    7. localidad: string.
    8. telefono: string.
    9. fecha_inicio: Date.
    10. fecha_cese: Date.
    11. nombre_contacto_emergencia: string.
    12. telefono_contacto_emergencia: string.
    13. puesto_laboral: string.
    14. profesion: string.
    15. obra_social: string.
    16. nro_afiliado: string.
    17. condicion: string.
    18. activo: boolean.
    19. titulo: file.
    20. copia_dni: file.
    21. cv_actualizado: file.
    """
    miembro_actual = equipo.find_miembro_by_id(id)
    if not miembro_actual:
        flash("Miembro no encontrado", "danger")
        return redirect(url_for("miembros.buscar_miembros"))
    
    try:
        validations.validar_editar_miembro(miembro_actual, request)
        documentos.validar_tamaño_documento(request.files)
    except Exception as error:
        flash(f"{error}", "danger")
        return redirect(url_for("miembros.editar_miembro", id=id))
  
    try:
        documentos_url = documentos.almacenar_documentos(files=request.files, file_keys=equipo.archivos_esperados(), modulo="miembros")
        documentos.eliminar_documentos_previos(miembro=miembro_actual, documentos_url=documentos_url, claves_documentos=equipo.archivos_esperados())
    except Exception as error:
        flash(f"Error al subir los documentos. Intente más tarde.", "danger")
        return redirect(url_for("miembros.editar_miembro", id=id))

    miembro_nueva_info = {
        "nombre": request.form.get("nombre"),
        "apellido": request.form.get("apellido"),
        "email": request.form.get("email"),
        "dni": request.form.get("dni"),
        "domicilio": request.form.get("domicilio"),
        "localidad": request.form.get("localidad"),
        "telefono": request.form.get("telefono"),
        "fecha_inicio": request.form.get("fecha_inicio"),
        "fecha_cese": validations.corregir_fecha(request.form.get("fecha_cese")),
        "nombre_contacto_emergencia": request.form.get("nombre_contacto_emergencia"),
        "telefono_contacto_emergencia": request.form.get("telefono_contacto_emergencia"),
        "profesion": Profesion[request.form.get("profesion")],
        "puesto_laboral": PuestoLaboral[request.form.get("puesto_laboral")],
        "obra_social": request.form.get("obra_social"),
        "nro_afiliado": request.form.get("nro_afiliado"),
        "condicion": Condicion[request.form.get("condicion")],
        "activo": bool(request.form.get("activo")),
        "titulo_url":documentos_url.get("titulo") or miembro_actual.titulo_url,  
        "copia_dni_url": documentos_url.get("copia_dni") or miembro_actual.copia_dni_url, 
        "cv_actualizado_url": documentos_url.get("cv_actualizado") or miembro_actual.cv_actualizado_url 
    }
        
    equipo.update_miembro(miembro_actual, **miembro_nueva_info)
    flash("Miembro editado correctamente")

    return redirect(url_for("miembros.buscar_miembros"))



@bp_miembros.post("/eliminar/<int:miembro_id>")
@tiene_permiso("miembro_destroy")
def eliminar_miembro(miembro_id):
    """
    Elimina un miembro y redirige a la lista de miembros
    Recibe:
    1. miembro_id: integer.
    """
    try:
        equipo.delete_miembro(miembro_id)
        flash("Miembro eliminado correctamente")
    except Exception as error:
        flash("No es posible realizar la acción", "danger")
    return redirect(url_for("miembros.buscar_miembros"))


@bp_miembros.post("/des_asociar_usuario/<int:miembro_id>")
@tiene_permiso("miembro_update")
def des_asociar_usuario_post(miembro_id):
    """
    Desasocia un miembro a un usuario
    Recibe: 
    1. miembro_id: integer.  
    """

    try:
        miembro = equipo.find_miembro_by_id(miembro_id)
        if miembro: 
            validations.validar_des_asociar_miembro_a_usuario(miembro)
            equipo.desasociar_miembro_a_usuario(miembro)
            flash("Desasociación del usuario realizado con éxito")
        else :
            flash("Miembro no encontrado")
    except ValueError as e:
        flash("No se pudo asociar/desasociar el miembro al usuario")
    
    return redirect(url_for("miembros.buscar_miembros"))


@bp_miembros.post("/asociar_usuario/<int:miembro_id>")
@tiene_permiso("miembro_update")
def asociar_usuario_post(miembro_id):
    """
    Asocia un miembro a un usuario
    Recibe:
    1. miembro_id: integer.
    2. usuario_id: integer.
    """
    usuario_id = request.form.get("usuario_id")
    try:
        miembro = equipo.find_miembro_by_id(miembro_id)
        usuario = services.obtener_usuario_id(usuario_id)
        if (miembro and usuario):
            validations.validar_asociar_miembro_a_usuario(miembro, usuario)
            equipo.asociar_miembro_a_usuario(miembro, usuario)
            flash("Asociación realizada con éxito")
        else :
            flash("No se pudo asociar el miembro al usuario")
    except ValueError as e:
        flash(f"Error: {e}")
    
    return redirect(url_for("miembros.buscar_miembros"))


@bp_miembros.get("/listar")
@tiene_permiso("miembro_index")
def buscar_miembros():
    """
    Ruta para obtener la lista de miembros. Se obtienen los miembros según los filtros ingresados. 
    En caso de no haber filtros, se obtienen todos los miembros ordenados por nombre.
    Recibe los parámetros opcionales: 
    1. term: string.
    2. tipo: nombre, apellido, dni, email.
    3. orden: asc/desc.
    4. page: integer.
    5. puesto_laboral: Administrativo, terapeuta, Conductor, etc.
    7. estado: ambos, activo, no activos.
    """
    queryparams = request.args.to_dict()
    
    if(queryparams.get('tipo') == 'dni' 
       and not(queryparams.get('term')).isdigit()):
        flash("El DNI debe ser un número", "danger")
        return redirect(url_for("miembros.buscar_miembros"))
    
    pagina_actual = request.args.get('page', 1, type=int)
    queryparams.pop('page', None)
    
    resultado = equipo.busqueda_miembros(queryparams, page_num=pagina_actual) 

    puestos = PuestoLaboral
    headers = ["Nombre", "Apellido","Email","DNI" ,"Puesto laboral", "Activo" ,"Miembro creado",""]
    usuarios_disponibles = services.obtener_usuarios_sin_miembro()

    usuario_actual = services.obtener_usuario_email(session.get("user"))
    permisos = services.obtener_permisos_usuario(session.get("user"))
    system_admin = usuario_actual.rol.nombre == "System Admin"

    return render_template("miembros/lista.html", 
        permisos=permisos,
        controlador="miembros.buscar_miembros" ,
        miembros=resultado, 
        query=queryparams, 
        headers=headers, 
        puestos=puestos, 
        usuarios_disponibles=usuarios_disponibles, 
        system_admin=system_admin)


@bp_miembros.post("/bloquear_desbloquear/<int:miembro_id>")
@tiene_permiso("miembro_update")
def bloquear_desbloquear_miembro(miembro_id):
    """
    Bloquea o desbloquea un miembro
    Recibe:
    1. miembro_id: integer.
    """
    try:
        equipo.bloquear_desbloquear_miembro(miembro_id)
        flash("Miembro bloqueado/desbloqueado correctamente")
    except Exception as error:
        flash("No se pudo bloquear/desbloquear el miembro")
    
    return redirect(url_for("miembros.buscar_miembros"))
