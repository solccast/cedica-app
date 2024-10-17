from flask import Blueprint, render_template, request, url_for, redirect, flash, session, jsonify
from src.core import equipo
from src.web.helpers import validators
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo.miembro import Condicion   
from src.core.equipo.miembro import Profesion
from src.core.equipo.miembro import Miembro
from src.core.users.services import services
from src.core.users.decorators.decorators import tiene_permiso
from src.core.users.models.usuario import Usuario
from src.core.users.models.rol import Rol
from src.web.helpers import documentos
from src.core.equipo import validations 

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
    Retorna el formulario para crear un miembro
    """
    profesiones = Profesion
    puestos = PuestoLaboral
    condicion = Condicion

    permisos=services.obtener_permisos_usuario(session.get("user"))
    queryparams = request.args.to_dict()
    return render_template("miembros/crear_usuario.html", profesiones=profesiones, condicion=condicion, puestos=puestos, miembro=None, permisos=permisos, **queryparams)


@bp_miembros.post("/crear")
@tiene_permiso("miembro_create")
def crear_miembro_post():
    """
    Crea un miembro con los datos del formulario y redirige a la lista de miembros
    """

    if not validators.verificar_dni(request.form.get("dni")):
        flash("DNI invalido")
        return jsonify({"message": "DNI existente"}), 400

    if not validators.validar_profesion(request.form.get("profesion")):
        flash("Profesion invalida")
        return jsonify({"message": "Profesion invalida"}), 400


    if not validators.validar_puesto_laboral(request.form.get("puesto_laboral")):
        flash("Puesto laboral invalido")
        return jsonify({"message": "Puesto laboral invalido"}), 400
    

    if not validators.validar_condicion(request.form.get("condicion")): 
        flash("Condicion invalida")
        return jsonify({"message": "Condicion invalida"}), 400
    
    documentos_url = documentos.almacenar_documentos(files=request.files, file_keys=["documentos"], modulo="miembros")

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
        print(miembro_data)
        validations.validar_crear_miembro(miembro_data)
        miembro_data["puesto_laboral"] = PuestoLaboral[request.form.get('puesto_laboral')]
        miembro_data["profesion"] = Profesion[request.form.get("profesion")]
        miembro_data["condicion"] = Condicion[request.form.get("condicion")]
        try:
            documentos_url = documentos.almacenar_documentos(files=request.files, file_keys=equipo.archivos_esperados(), modulo="miembros")
            miembro_data["titulo_url"] = documentos_url.get("titulo")
            miembro_data["copia_dni_url"] = documentos_url.get("copia_dni")
            miembro_data["cv_actualizado_url"] = documentos_url.get("cv_actualizado")
        except Exception as error:
            print(error)
            flash(f"Error al subir los documentos: {error}", "danger")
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

    return render_template("miembros/crear_usuario.html", profesiones=profesiones, condicion=condicion, puestos=puestos, miembro=miembro, permisos=permisos)


@bp_miembros.post("/editar/<int:id>")
@tiene_permiso("miembro_update")
def editar_miembro_post(id):
    """
    Edita un miembro con los datos del formulario y redirige a la lista de miembros
    """

    if id is None:
        return jsonify({"mensaje": "Id invalido"})
    
    try:
        validations.validar_editar_miembro(id, request)
    except Exception as error:
        flash(f"{error}", "danger")
        return redirect(url_for("miembros.editar_miembro", id=id))

    miembro_actual = equipo.find_miembro_by_id(id)    
    documentos_url = documentos.almacenar_documentos(files=request.files, file_keys=equipo.archivos_esperados(), modulo="miembros")

    miembro_nueva_info = {
        "id": id,
        "nombre": request.form.get("nombre"),
        "apellido": request.form.get("apellido"),
        "email": request.form.get("email"),
        "dni": request.form.get("dni"),
        "domicilio": request.form.get("domicilio"),
        "localidad": request.form.get("localidad"),
        "telefono": request.form.get("telefono"),
        "fecha_inicio": request.form.get("fecha_inicio"),
        "fecha_cese": validators.corregir_fecha(request.form.get("fecha_cese")),
        "nombre_contacto_emergencia": request.form.get("nombre_contacto_emergencia"),
        "telefono_contacto_emergencia": request.form.get("telefono_contacto_emergencia"),
        "profesion": Profesion[request.form.get("profesion")],
        "puesto_laboral": PuestoLaboral[request.form.get("puesto_laboral")],
        "obra_social": request.form.get("obra_social"),
        "nro_afiliado": request.form.get("nro_afiliado"),
        "condicion": Condicion[request.form.get("condicion")],
        "activo": bool(request.form.get("activo")),
        "titulo_url":documentos_url.get("titulo") or miembro_actual.titulo_url,  # Asigna la URL del título si existe
        "copia_dni_url": documentos_url.get("copia_dni") or miembro_actual.copia_dni_url,  # Asigna la URL de la copia DNI si existe
        "cv_actualizado_url": documentos_url.get("cv_actualizado") or miembro_actual.cv_actualizado_url # Asigna la URL del CV actualizado si existe
    }
        

    equipo.update_miembro(**miembro_nueva_info)
    flash("Miembro editado correctamente")

    email = session.get("user")
    permisos = services.obtener_permisos_usuario(email)

    return redirect(url_for("miembros.buscar_miembros"))



@bp_miembros.post("/eliminar/<int:miembro_id>")
@tiene_permiso("miembro_destroy")
def eliminar_miembro(miembro_id):
    """
    Elimina un miembro y redirige a la lista de miembros
    """
    equipo.delete_miembro(miembro_id)
    flash("Miembro eliminado correctamente")
    return redirect(url_for("miembros.buscar_miembros"))


@bp_miembros.post("/des_asociar_usuario/<int:miembro_id>")
@tiene_permiso("miembro_update")
def des_asociar_usuario_post(miembro_id):
    """
    Desasocia o asocia, según corresponda, un miembro a un usuario  
    """

    usuario_email = request.form.get("usuario_email")

    try:
        equipo.des_asociar_miembro_a_usuario(miembro_id=miembro_id, usuario_email=usuario_email)
        flash("Asignacion realizada correctamente")
    except:
        flash("No se pudo asociar el miembro al usuario")
    
    return redirect(url_for("miembros.buscar_miembros"))


@bp_miembros.get("/listar")
@tiene_permiso("miembro_index")
def buscar_miembros():
    """
    Muestra la lista de miembros con opciones de filtrado y paginación
    """

    queryparams = request.args.to_dict()
    pagina_actual = request.args.get('page', 1, type=int)
    queryparams.pop('page', None)

    resultado = equipo.busqueda_miembros(queryparams, page_num=pagina_actual) #Los resultados acá ya deberían estar paginados

    puestos=PuestoLaboral
    headers = ["Nombre", "Apellido","Email", "Posee un usuario", "Activo" ,""]
    usuarios_disponibles = services.obtener_usuarios_sin_miembro()

    usuario_actual=services.obtener_usuario_email(session.get("user"))
    permisos = services.obtener_permisos_usuario(session.get("user"))
    system_admin = usuario_actual.rol.nombre == "System Admin"

    return render_template("miembros/lista.html", permisos=permisos,controlador="miembros.buscar_miembros" ,miembros=resultado, query=queryparams, headers=headers, puestos=puestos, usuarios_disponibles=usuarios_disponibles, system_admin=system_admin)



