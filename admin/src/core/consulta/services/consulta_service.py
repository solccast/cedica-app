from src.core.consulta.models.consulta import Consulta, EstadoConsulta
from src.core.database import db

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

def crear_consulta(datos):
    """
    Crea una nueva consulta con los datos proporcionados.
    """
    nueva_consulta = Consulta(
        nombre_completo=datos.get("nombre_completo"),
        email=datos.get("email"),
        mensaje=datos.get("mensaje"),
        estado=EstadoConsulta.PENDIENTE  # Estado inicial predeterminado
    )
    guardar_consulta(nueva_consulta)
    return nueva_consulta

def obtener_consulta_por_id(consulta_id):
    """
    Obtiene una consulta específica por ID.
    Si no se encuentra, lanza un error 404.
    """
    return Consulta.query.get_or_404(consulta_id)

def actualizar_consulta(consulta_id, datos):
    """
    Actualiza una consulta existente con los datos proporcionados.
    """
    consulta = obtener_consulta_por_id(consulta_id)
    if "estado" in datos:
        consulta.estado = datos["estado"]
    if "comentario" in datos:
        consulta.comentario = datos["comentario"]
    guardar_consulta(consulta)
    return consulta

def eliminar_consulta_por_id(consulta_id):
    """
    Elimina una consulta específica por ID.
    """
    consulta = obtener_consulta_por_id(consulta_id)
    eliminar_consulta(consulta)

def obtener_consultas(estado=None, orden="asc"):
    """
    Obtiene todas las consultas aplicando filtros opcionales y ordenamiento.
    """
    query = Consulta.query
    if estado:
        query = query.filter_by(estado=estado)

    if orden == "desc":
        query = query.order_by(Consulta.creado_en.desc())
    else:
        query = query.order_by(Consulta.creado_en.asc())

    return query.all()