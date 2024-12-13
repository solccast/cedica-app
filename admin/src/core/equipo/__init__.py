from src.core.equipo.miembro import Miembro, Profesion, PuestoLaboral, Condicion
from src.core.database import db
from src.core.users.services import services
from src.core.payments.services import services as payment_services
from src.core import constants
from src.web.helpers import documentos
from sqlalchemy import func


def create_miembro(**kwargs):
    """
        Metodo que crea un miembro en la base de datos
    """

    miembro = Miembro(**kwargs)
    db.session.add(miembro)
    db.session.commit()
    return miembro


def miembros_disponibles_pago():
    """
        Metodo que lista los miembros activos sin paginación ordenados de forma ascendente por apellido
    """

    return Miembro.query.filter_by(activo=True).order_by(Miembro.apellido.asc()).all()


def miembro_disponible_para_pago(miembro):
    """
        Metodo que verifica si un miembro está disponible para recibir pagos
    """

    return miembro.activo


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


def update_miembro(miembro, **kwargs):
    """
        Metodo que actualiza la información de un miembro
    """
    miembro.update(**kwargs)
    db.session.commit()

    return miembro


def delete_miembro(id):
    """
        Metodo que elimina un miembro
    """
    miembro = find_miembro_by_id(id)

    if miembro:
        pagos = miembro.pagos 
        for pago in pagos:
            payment_services.eliminar_pago(pago)
        
        claves = archivos_esperados()
        for clave in claves:
            documento_url = getattr(miembro, f"{clave}_url", None)
            if documento_url:
                documentos.borrar_documento(documento_url)

        db.session.delete(miembro)
        db.session.commit()
    else :
        raise ValueError(f"Miembro con ID {id} no encontrado.")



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

 
def obtener_miembro_asociado_usuario(usuario):
    """
    Metodo que obtiene el miembro asociado a un usuario
    """
    return Miembro.query.filter_by(usuario_id=usuario.id).first()


def asociar_miembro_a_usuario(miembro, usuario):
    """
        Metodo que asocia un miembro a la cuenta de un usuario
    """

    if miembro: 
        miembro.asociar_usuario(usuario.id)
        db.session.commit()
    else:
        raise ValueError(f"No se pudo realizar la acción") 
    
    return miembro


def desasociar_miembro_a_usuario(miembro):
    """
        Metodo que desasocia un miembro a la cuenta de un usuario
    """
    if miembro: 
        miembro.desasociar_usuario()
        db.session.commit()
    else: 
        raise ValueError(f"No se pudo realizar la acción")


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
    return query.paginate(page=page_num, per_page=constants.PER_PAGE, error_out=True)


def obtener_miembros_puesto_laboral(puesto_laboral):
    """
        Metodo que obtiene los miembros por puesto laboral
    """
    return Miembro.query.filter_by(puesto_laboral=puesto_laboral).all()


def obtener_miembro_por_id_y_puesto(puesto_laboral, id):
    """
    Filtra los miembros por puesto laboral y retorna el que coincide con el id.
    """
    miembro = Miembro.query.filter_by(puesto_laboral=puesto_laboral, id=id).first()

    return miembro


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


#Funciones asociadas al módulo de estadísticas
def count_total_members():
    """Retorna el total de usuarios registrados."""
    return db.session.query(func.count(Miembro.id)).scalar()


def count_members_by_condition(condition):
    """Retorna el número de usuarios basado en una condición."""
    return db.session.query(func.count(Miembro.id)).filter(condition).scalar()