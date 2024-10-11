from flask import Blueprint, render_template, request, url_for, redirect, flash, session, jsonify
from src.core import equipo
from src.web.helpers import validators
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo.miembro import Condicion   
from src.core.equipo.miembro import Profesion
#from src.core.users.services.services import obtener_usuarios

bp_miembros = Blueprint("miembros", __name__, url_prefix="/miembros")

@bp_miembros.get('/listar')
@bp_miembros.get("/listar/<int:page_num>")
def listar_miembros(page_num=1):
    miembros = equipo.list_miembros(page_num)
    headers = ["ID", "Nombre", "Apellido", "DNI" ,"Email", "Posee un usuario", "Activo" ,""]
    return render_template("miembros/lista.html", miembros=miembros, headers=headers)
    

@bp_miembros.get("/ver/<int:id>")
def ver_miembro(id):
    headers=["Datos", ""]
    miembro = equipo.find_miembro_by_id(id)

    if not miembro:
        #flash("Miembro no encontrado")
        return jsonify({"message": "Miembro no encontrado"}), 404
    
    detalle = ["Nombre", "Apellido", "DNI", "Email", "Domicilio", "Localidad", "Telefono", "Fecha de Inicio", "Fecha de Cese", "Contacto de Emergencia", "Profesion", "Puesto Laboral", "Obra Social", "Nro de Afiliado", "Condicion", "Activo"]
    return render_template("miembros/ver_miembro.html", miembro=miembro, headers=headers, detalle=detalle)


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

    if not validators.verificar_dni(request.form.get("dni")):
        #flash("DNI invalido")
        return jsonify({"message": "DNI existente"}), 400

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

    return redirect(url_for("miembros.listar_miembros"))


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



@bp_miembros.post("/eliminar/<int:miembro_id>")
def eliminar_miembro(miembro_id):
    equipo.delete_miembro(miembro_id)
    flash("Miembro eliminado correctamente")
    return redirect(url_for("miembros.listar_miembros"))


@bp_miembros.get("/asociar_usuario")
def asociar_usuario():
    #usuarios = obtener_usuarios('email')
    miembros = equipo.list_miembros()
    #return render_template("miembros/asociar_usuario.html", usuarios=usuarios, miembros=miembros)
    miembros_serializables = []
    for miembro in miembros:
        miembros_serializables.append({
            "id": miembro.id,
            "nombre": miembro.nombre,
            "apellido": miembro.apellido,
            "dni": miembro.dni,
            "email": miembro.email,
            "profesion": miembro.profesion.value,  # Asumiendo que profesión es un enum
            "puesto_laboral": miembro.puesto_laboral.value,  # Asumiendo lo mismo para puesto_laboral
            "condicion": miembro.condicion.value,  # Asumiendo que condición también es un enum
            "activo": miembro.activo,
            "fecha_inicio": miembro.fecha_inicio.strftime('%d/%m/%Y') if miembro.fecha_inicio else None,
            "fecha_cese": miembro.fecha_cese.strftime('%d/%m/%Y') if miembro.fecha_cese else None
        })
    
    # Devuelve los miembros en formato JSON serializable
    return jsonify({"miembros": miembros_serializables})
    return jsonify(miembros)


@bp_miembros.post("/asociar_usuario")
def asociar_usuario_post():
    miembro_id = request.get("miembro_id")
    usuario_id = request.form.get("usuario_id")
    equipo.asociar_usuario_a_miembro(miembro_id=miembro_id, usuario_id=usuario_id)
    return redirect(url_for("miembros.listar_miembros"))


@bp_miembros.get("/buscar/")
@bp_miembros.get("/buscar/<int:page_num>")
def buscar_miembros(page_num=1):
    queryparams = request.args
    print(queryparams)
    resultado = equipo.busqueda_miembros(queryparams, page_num=page_num) #Los resultados acá ya deberían estar paginados

    """
    Esto hay que mejorarlo obviamente. Investigar sobre objetos serializables
    """
    resultado_serializable = []
    if resultado:
        for miembro in resultado:
            resultado_serializable.append({
                "id": miembro.id,
                "nombre": miembro.nombre,
                "apellido": miembro.apellido,
                "dni": miembro.dni,
                "email": miembro.email,
                "profesion": miembro.profesion.value,
                "puesto_laboral": miembro.puesto_laboral.value,
                "condicion": miembro.condicion.value,
                "activo": miembro.activo,
                "fecha_inicio": miembro.fecha_inicio.strftime('%d/%m/%Y') if miembro.fecha_inicio else None,
                "fecha_cese": miembro.fecha_cese.strftime('%d/%m/%Y') if miembro.fecha_cese else None
            })
    return jsonify(resultado_serializable)
    return render_template("miembros/buscar_miembro.html")