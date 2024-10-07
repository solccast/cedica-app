from flask import Blueprint, render_template, request, url_for, redirect, flash, session, jsonify
from src.core import equipo
from src.web.helpers import validators
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo.miembro import Condicion   
from src.core.equipo.miembro import Profesion

bp_miembros = Blueprint("miembros", __name__, url_prefix="/miembros")

@bp_miembros.get("/listar")
def listar_miembros():
    miembros = equipo.list_miembros()
    headers = ["ID", "Nombre", "Apellido", "DNI" ,"Email", "Profesion", "Puesto Laboral", "Condicion", "Activo", "OPERACIONES"]
    return render_template("miembros/lista.html", miembros=miembros, headers=headers)
    

@bp_miembros.get("/crear")
def crear_miembro():
    """
    Retorna el formulario para crear un miembro
    """
    profesiones = Profesion
    puestos = PuestoLaboral
    condicion = Condicion

    return render_template("miembros/crear_usuario.html", profesiones=profesiones, condicion=condicion, puestos=puestos, miembro=None)


@bp_miembros.post("/crear")
def crear_miembro_post():
    """
    Crea un miembro con los datos del formulario y redirige a la lista de miembros
    """

    if not validators.validar_profesion(request.form.get("profesion")):
        #flash("Profesion invalida")
        return jsonify({"message": "Profesion invalida"}), 400


    if not validators.validar_puesto_laboral(request.form.get("puesto_laboral")):
        #flash("Puesto laboral invalido")
        return jsonify({"message": "Puesto laboral invalido"}), 400
    

    if not validators.validar_condicion(request.form.get("condicion")): 
        #flash("Condicion invalida")
        return jsonify({"message": "Condicion invalida"}), 400
    

    miembro_data = {
        "nombre": request.form.get("nombre"),
        "apellido": request.form.get("apellido"),
        "dni": request.form.get("dni"),
        "domicilio": request.form.get("domicilio"),
        "localidad": request.form.get("localidad"),
        "telefono": request.form.get("telefono"),
        "fecha_inicio": request.form.get("fecha_inicio"),
        "fecha_cese": validators.corregir_fecha(request.form.get("fecha_cese")),
        "nombre_contacto_emergencia": request.form.get("nombre_contacto_emergencia"),
        "telefono_contacto_emergencia": request.form.get("telefono_contacto_emergencia"),
        "puesto_laboral": PuestoLaboral[request.form.get('puesto_laboral')],
        "profesion": Profesion[request.form.get("profesion")],
        "obra_social": request.form.get("obra_social"),
        "nro_afiliado": request.form.get("nro_afiliado"),
        "condicion": Condicion[request.form.get("condicion")],
        "activo": bool(request.form.get("activo"))  # Convertir a booleano
    }
    
    equipo.create_miembro(**miembro_data)
    #flash("Miembro creado correctamente")

    return (jsonify({"message": "Miembro creado correctamente"}), 200)


@bp_miembros.get("/editar/<int:id>")
def editar_miembro(id):
    profesiones = Profesion
    puestos = PuestoLaboral
    condicion = Condicion
    miembro = equipo.find_miembro_by_id(id)
    print(miembro)
    return render_template("miembros/crear_usuario.html", profesiones=profesiones, condicion=condicion, puestos=puestos, miembro=miembro)


@bp_miembros.post("/editar/<int:id>")
def editar_miembro_post(id):
    if id is None:
        return jsonify({"mensaje": "Id invalido"})
    
    miembro_nueva_info = {
        "id": id,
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
        "profesion": Profesion[request.form.get("profesion")],
        "puesto_laboral": PuestoLaboral[request.form.get("puesto_laboral")],
        "obra_social": request.form.get("obra_social"),
        "nro_afiliado": request.form.get("nro_afiliado"),
        "condicion": Condicion[request.form.get("condicion")],
        "activo": bool(request.form.get("activo"))
    }
        
    

    equipo.update_miembro(**miembro_nueva_info)
    #flash("Miembro editado correctamente")
    return redirect(url_for("miembros.listar_miembros"))


@bp_miembros.delete("/eliminar")
def eliminar_miembro():
    id = request.args.get("id")
    equipo.delete_miembro(id)
    flash("Miembro eliminado correctamente")