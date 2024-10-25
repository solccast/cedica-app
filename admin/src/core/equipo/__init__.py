from src.core.equipo.miembro import Miembro, Profesion, PuestoLaboral, Condicion
from src.core.database import db
from src.core.users.services import services

def create_miembro(**kwargs):
    """
        Metodo que crea un miembro en la base de datos
    """

    miembro = Miembro(**kwargs)
    db.session.add(miembro)
    db.session.commit()
    return miembro


def list_miembros(page_num):
    """
        Metodo que lista los miembros
    """
    return Miembro.query.paginate(page=page_num,per_page=15,error_out=True)



def find_miembro_by_id(id):
    """
        Metodo que obtiene un miembro por su id
    """
    return Miembro.query.filter_by(id=id).first()


def find_miembro_by_email(email):
    """
        Metodo que obtiene un miembro por su email
    """
    return Miembro.query.filter_by(email=email).first()


def find_miembro_by_dni(dni):
    """
        Metodo que obtiene un miembro por su dni
    """
    return Miembro.query.filter_by(dni=dni).first()


def update_miembro(**kwargs):
    """
        Metodo que actualiza la información de un miembro
    """

    miembro = find_miembro_by_id(kwargs.get("id"))

    if miembro is None:
        return None

    miembro.update(**kwargs)
    db.session.commit()

    return miembro


def delete_miembro(id):
    """
        Metodo que elimina un miembro
    """
    miembro = find_miembro_by_id(id)
    if miembro:
        db.session.delete(miembro)
        db.session.commit()



def obtener_profesiones():
    """
        Metodo que obtiene las profesiones
    """
    return Profesion.valores()


def obtener_puestos_laborales():
    """
        Metodo que obtiene los puestos laborales
    """
    return PuestoLaboral.valores()


def obtener_condiciones():
    """
        Metodo que obtiene las condiciones
    """
    return Condicion.valores()


def condicion_existe(nombre_condicion):
    """
        Metodo que verifica si una condicion existe
    """
    return (nombre_condicion in obtener_condiciones())


def puesto_laboral_existe(nombre_puesto):
    """
        Metodo que verifica si un puesto laboral existe
    """
    return (nombre_puesto in obtener_puestos_laborales())


def profesion_existe(nombre_profesion):
    """
        Metodo que verifica si una profesion existe
    """
    return (nombre_profesion in obtener_profesiones())

 

def des_asociar_miembro_a_usuario(miembro_id, usuario_email):
    """
        Metodo que asocia un miembro a la cuenta de un usuario
    """
    
    miembro = find_miembro_by_id(miembro_id)
    
    # Manejo del caso donde no se encuentra el miembro
    if not miembro:
        raise ValueError(f"Miembro con ID {miembro_id} no encontrado.")

    if (miembro.usuario_id): 
        miembro.desasociar_usuario()
    else:    
        #Buscar si el usuario ya tiene asociado un miembro
        usuario = services.obtener_usuario_email(usuario_email)

        miembro_asociado = Miembro.query.filter_by(usuario_id=usuario.id).first()

        if not miembro_asociado:
            miembro.asociar_usuario(usuario.id)
        else:
            raise ValueError(f"El usuario {usuario_email} ya tiene un miembro asociado")
    
    db.session.commit()
    
    return miembro


def busqueda_miembros(queryparams, page_num=1):
    """
        Método que realiza una búsqueda de miembros por los campos:
        Nombre, Apellido, DNI, Email, Puesto Laboral y Estado.
        Además permite ordenar los resultados por nombre, apellido o fecha de creación
        de manera ascendente o descendente.
    """

    query = Miembro.query

    # Filtro de búsqueda
    term = queryparams.get("term", "")
    tipo = queryparams.get("tipo", "nombre")  # Por defecto se busca por nombre

    if tipo == "nombre":
        query = query.filter(Miembro.nombre.ilike(f"%{term}%"))
    elif tipo == "apellido":
        query = query.filter(Miembro.apellido.ilike(f"%{term}%"))
    elif tipo == "dni":
        query = query.filter(Miembro.dni.ilike(f"%{term}%"))
    elif tipo == "email":
        query = query.filter(Miembro.email.ilike(f"%{term}%"))
    
    if queryparams.get("puesto_laboral"):
        print(queryparams.get("puesto_laboral"))
        query = query.filter(Miembro.puesto_laboral == PuestoLaboral[queryparams.get("puesto_laboral")])

    # Filtro de estado
    estado = queryparams.get("estado", "ambos")  # Por defecto mostrar ambos

    if estado == "activo":
        query = query.filter(Miembro.activo == True)
    elif estado == "inactivo":
        query = query.filter(Miembro.activo == False)

    # Ordenamiento
    ordenar_por = queryparams.get("orden", "nombre")  # Por defecto se ordena por nombre
    direccion = queryparams.get("ordenacion", "asc")  # Por defecto ascendente

    if ordenar_por == "nombre":
        orden = Miembro.nombre.asc() if direccion == "asc" else Miembro.nombre.desc()
    elif ordenar_por == "apellido":
        orden = Miembro.apellido.asc() if direccion == "asc" else Miembro.apellido.desc()
    elif ordenar_por == "fecha_creacion":
        orden = Miembro.created_at.asc() if direccion == "asc" else Miembro.created_at.desc()
    else:
        orden = Miembro.nombre.asc()  # Ordenar por nombre si no se especifica otro campo

    # Aplicar orden
    query = query.order_by(orden)

    # Devolver los resultados paginados
    return query.paginate(page=page_num, per_page=10, error_out=True)


def obtener_miembros_puesto_laboral(puesto_laboral):
    """
        Metodo que obtiene los miembros por puesto laboral
    """
    return Miembro.query.filter_by(puesto_laboral=puesto_laboral).all()


def archivos_esperados():
    """
    Retorna los nombres de los archivos esperados para un miembro.
    """
    return ["titulo", "copia_dni", "cv_actualizado"]


def bloquear_desbloquear_miembro(id):
    """
    Bloquea o desbloquea un miembro.
    """
    miembro = find_miembro_by_id(id)

    if miembro is None:
        raise ValueError(f"Miembro con ID {id} no encontrado.")

    miembro.activar_desactivar() 
    db.session.commit()

    return miembro