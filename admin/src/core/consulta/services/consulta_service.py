from datetime import datetime
from src.core.consulta.models.consulta import Consulta, EstadoConsulta
from src.core.database import db
from src.core import constants

def guardar_consulta(consulta):
    """
    Guarda una consulta en la base de datos.
    """
    db.session.add(consulta)
    db.session.commit()

def eliminar_consulta(consulta):
    """
    Elimina una consulta de la base de datos.
    """
    db.session.delete(consulta)
    db.session.commit()


def crear_consulta(**datos):
    """
    Crea una nueva consulta con los datos proporcionados.
    """
    nueva_consulta = Consulta(
        title=datos.get("title"),
        email=datos.get("email"),
        description=datos.get("description"),
        comment=datos.get("comment"),
        created_at=datos.get("created_at"),
        closed_at=datos.get("closed_at"),
    )

    guardar_consulta(nueva_consulta)
    return nueva_consulta


def obtener_consulta_por_id(consulta_id):
    """
    Obtiene una consulta específica por ID.
    Si no se encuentra, lanza un error 404.
    """
    return Consulta.query.get_or_404(consulta_id)

def actualizar_consulta(consulta, datos):
    """
    Actualiza una consulta existente con los datos proporcionados.
    """
    datos['status'] = EstadoConsulta[datos['status']]

    consulta.update(**datos) 
    guardar_consulta(consulta)

    return consulta


def eliminar_consulta_por_id(consulta_id):
    """
    Elimina una consulta específica por ID.
    """
    consulta = obtener_consulta_por_id(consulta_id)
    eliminar_consulta(consulta)


def obtener_consultas(page_num=1, estado=None, orden="asc"):
    """
    Obtiene todas las consultas aplicando filtros opcionales y ordenamiento.
    """
    query = Consulta.query
    if estado:
        query = query.filter(Consulta.status == EstadoConsulta[estado])

    if orden == "desc":
        query = query.order_by(Consulta.created_at.desc())
    else:
        query = query.order_by(Consulta.created_at.asc())

    return query.paginate(page=page_num, per_page=constants.PER_PAGE, error_out=False)