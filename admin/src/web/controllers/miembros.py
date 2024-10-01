from flask import Blueprint, render_template, request, url_for, redirect, flash, session
from src.core import equipo


bp_miembros = Blueprint("miembros", __name__, url_prefix="/miembros")

@bp_miembros.get("/listar")
def listar_miembros():
    miembros = equipo.list_miembros()
    return render_template("miembros/listar.html", miembros=miembros)


@bp_miembros.get("/crear")
def crear_miembro():
    """
    Retorna el formulario para crear un miembro
    """
    profesiones = equipo.obtener_profesiones() 
    puestos = equipo.obtener_puestos_laborales()
    condicion = equipo.obtener_condiciones()

    return render_template("miembros/crear_usuario.html", profesiones=profesiones, condicion=condicion, puestos=puestos)


@bp_miembros.post("/crear")
def crear_miembro_post():
    """
    Crea un miembro con los datos del formulario y redirige a la lista de miembros
    """
    miembro_data = {
        "nombre": request.form.get("nombre"),
        "apellido": request.form.get("apellido"),
        "dni": request.form.get("dni"),
        "domicilio": request.form.get("domicilio"),
        "localidad": request.form.get("localidad"),
        "telefono": request.form.get("telefono"),
        "fecha_inicio": request.form.get("fecha_inicio"),
        "fecha_cese": request.form.get("fecha_cese"),
        "nombre_contacto_emergencia": request.form.get("nombre_contacto_emergencia"),
        "telefono_contacto_emergencia": request.form.get("telefono_contacto_emergencia"),
        "profesion": request.form.get("profesion"),
        "puesto_laboral": request.form.get("puesto_laboral"),
        "obra_social": request.form.get("obra_social"),
        "nro_afiliado": request.form.get("nro_afiliado"),
        "condicion": request.form.get("condicion"),
        "activo": request.form.get("activo"),
        "usuario_id": request.form.get("usuario_id")
    }

    print('que ondas xd', miembro_data)
    #equipo.create_miembro(**miembro_data)
    #flash("Miembro creado correctamente")


    return redirect(url_for("miembros.listar_miembros"))


@bp_miembros.get("/editar/<int:id>")
def editar_miembro(id):
    miembro = equipo.find_miembro_by_id(id)
    return render_template("miembros/editar.html", miembro=miembro)


@bp_miembros.post("/editar/<int:id>")
def editar_miembro_post(id):
    nombre = request.form.get("nombre")
    apellido = request.form.get("apellido")
    dni = request.form.get("dni")
    domicilio = request.form.get("domicilio")
    localidad = request.form.get("localidad")
    telefono = request.form.get("telefono")
    fecha_inicio = request.form.get("fecha_inicio")
    fecha_cese = request.form.get("fecha_cese")
    nombre_contacto_emergencia = request.form.get("nombre_contacto_emergencia")
    telefono_contacto_emergencia = request.form.get("telefono_contacto_emergencia")
    profesion = request.form.get("profesion")
    puesto_laboral = request.form.get("puesto_laboral")
    obra_social = request.form.get("obra_social")
    nro_afiliado = request.form.get("nro_afiliado")
    condicion = request.form.get("condicion")
    activo = request.form.get("activo")
    usuario_id = request.form.get("usuario_id")
    equipo.update_miembro(id, nombre=nombre, apellido=apellido, dni=dni, domicilio=domicilio, localidad=localidad, telefono=telefono, fecha_inicio=fecha_inicio, fecha_cese=fecha_cese, nombre_contacto_emergencia=nombre_contacto_emergencia, telefono_contacto_emergencia=telefono_contacto_emergencia, profesion=profesion, puesto_laboral=puesto_laboral, obra_social=obra_social, nro_afiliado=nro_afiliado, condicion=condicion, activo=activo, usuario_id=usuario_id)
    flash("Miembro editado correctamente")
    return redirect(url_for("miembros.listar_miembros"))


@bp_miembros.get("/eliminar")
def eliminar_miembro():
    request.get(id)
    equipo.delete_miembro(id)
    flash("Miembro eliminado correctamente")