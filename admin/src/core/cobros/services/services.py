from src.core.database import db
from datetime import datetime
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import asc, desc, extract
from src.core.cobros.models.cobro import Cobro, MedioDePagoEnum
from src.core.equipo.miembro import Miembro
from src.core.amazonas import Amazona
from src.core import constants

def crear_cobro(data):
    """Creación de un cobro."""
    try:
        """Creación del cobro."""
        cobro = Cobro(
            fecha_pago=datetime.now(),
            medio_pago=MedioDePagoEnum[data['medio_pago']],
            monto=data['monto'],
            observaciones=data['observaciones'],
            recibido_por_id=data['recibido_por_id'],
            amazona_id=data['amazona_id']
        )

        """Almacenamiento del cobro en la BD."""
        db.session.add(cobro)
        db.session.commit()
        
        """Actualización del estado del jinete/amazona en la BD."""
        amazona = Amazona.query.get(data['amazona_id'])
        amazona.tiene_deuda = data['tiene_deuda']
        db.session.commit()
    
    except SQLAlchemyError as error:
        """Manejo del error en caso que la BD falle."""
        db.session.rollback()

        raise Exception(f"Error al registrar el cobro.")
    

def obtener_cobros(query_params):
    """Obtener cobros con búsqueda, ordenamiento y paginación."""

    """Obtención de todos los cobros junto con el usuario que recibe el dinero."""
    query = Cobro.query.join(Miembro, Cobro.recibido_por_id == Miembro.id)

    """Búsqueda opcional de los cobros por fecha, chequeando que no esté vacío."""
    if 'fecha_inicio' in query_params and query_params['fecha_inicio'] and 'fecha_fin' in query_params and query_params['fecha_fin']:
        fecha_inicio = query_params['fecha_inicio']
        fecha_fin = query_params['fecha_fin']
        query = query.filter(Cobro.fecha_pago.between(fecha_inicio, fecha_fin))

    """Búsqueda opcional de los cobros por medio de pago, chequeando que no esté vacío."""
    if 'medio_pago' in query_params and query_params['medio_pago']:
        query = query.filter(Cobro.medio_pago == MedioDePagoEnum[query_params['medio_pago']])

    """Búsqueda opcional de los cobros por nombre del usuario que lo recibe, chequeando que no esté vacío."""
    if 'nombre_recibido_por' in query_params and query_params['nombre_recibido_por']:
        query = query.filter(Miembro.nombre.ilike(f"%{query_params['nombre_recibido_por']}%"))

    """Búsqueda opcional de los cobros por apellido del usuario que lo recibe, chequeando que no esté vacío."""
    if 'apellido_recibido_por' in query_params and query_params['apellido_recibido_por']:
        query = query.filter(Miembro.apellido.ilike(f"%{query_params['apellido_recibido_por']}%"))

    """
    Ordenamiento de los cobros, sort_by indica la condición de ordenamiento que es la fecha de pago,
    y order indica si es de forma ascendente o descendente.
    """
    if 'sort_by' in query_params and 'order' in query_params:
        if query_params['sort_by'] == 'fecha_pago':
            query = query.order_by(asc(Cobro.fecha_pago) if query_params['order'] == 'asc' else desc(Cobro.fecha_pago))

    """
    Obtención del número de página actual, en caso de no haber definido uno se pone por defecto la página 1.
    Además se convierte a entero.
    """
    pagina = int(query_params.get('page', 1))

    """
    Paginación de la respuesta, error_out=false indica que si no existe
    la página mencionada no se debe generar un error sino retornar una lista vacía.
    """
<<<<<<< HEAD
    cobros_paginados = query.paginate(page=pagina, per_page=constants.PER_PAGE, error_out=False)
=======
    cobros_paginados = query.paginate(page=pagina, per_page=PAGINACION, error_out=False)
>>>>>>> 183a93f21a970c444ef5fc1af78e06f2e22b0e5f

    """Retorno de los cobros paginados."""
    return cobros_paginados


def actualizar_cobro(cobro, data):
    """Actualizar un cobro."""

    try:
        """Actualización del cobro con los datos provistos."""
        if cobro:
            if 'fecha_pago' in data:
                cobro.fecha_pago = data['fecha_pago']
            if 'medio_pago' in data:
                medio_pago = data['medio_pago']
                cobro.medio_pago = MedioDePagoEnum[medio_pago]
            if 'monto' in data:
                cobro.monto = data['monto']
            if 'observaciones' in data:
                cobro.observaciones = data['observaciones']
            if 'recibido_por_id' in data:
                cobro.recibido_por_id = data['recibido_por_id']
            if 'amazona_id' in data:
                cobro.amazona_id = data['amazona_id']

            """Almacenamiento del cobro en la BD."""
            db.session.commit()

            """Actualización del estado del jinete/amazona en la BD."""
            amazona = Amazona.query.get(data['amazona_id'])
            amazona.tiene_deuda = data['tiene_deuda']
            db.session.commit()

        return {"mensaje": "Cobro actualizado exitosamente."}
    
    except SQLAlchemyError as error:
        """Manejo del error en caso que la BD falle."""
        db.session.rollback()

        raise Exception(f"Error al actualizar el cobro.")


def eliminar_cobro(cobro_id):
    """Eliminación de un cobro."""
    try:
        """Se obtiene el cobro."""
        cobro = Cobro.query.get(cobro_id)
        
        """Eliminación del cobro en la BD."""
        if cobro:
            db.session.delete(cobro)
            db.session.commit()

        return {"mensaje": "Cobro eliminado exitosamente."}

    except SQLAlchemyError as error:
        """Manejo del error en caso que la BD falle."""
        db.session.rollback()

        raise Exception(f"Error al eliminar el cobro.")


def obtener_cobro(cobro_id):
    """Obtener cobro a partir del id."""
    return Cobro.query.get(cobro_id)


def obtener_miembros():
    """Obtener todos los miembros con fecha de cese null."""
    return Miembro.query.filter(Miembro.fecha_cese.is_(None)).all()


def obtener_amazonas():
    """Obtener todos los amazonas."""
    return Amazona.query.all()


def obtener_amazonas_sin_cobro_mes_actual():
    """Obtener todas las amazonas que no tienen cobros en el mes actual."""
    mes_actual = datetime.now().month
    anio_actual = datetime.now().year

    """Esta subconsulta obtiene los amazona_id de aquellos J&A que tienen un cobro en el mes y año actual."""
    subconsulta_cobros_mes_actual = db.session.query(Cobro.amazona_id).filter(
        extract('month', Cobro.fecha_pago) == mes_actual,
        extract('year', Cobro.fecha_pago) == anio_actual
    ).subquery()

    """Filtra todas los J&A que no tienen cobros en el mes actual."""
    amazonas_sin_cobro = Amazona.query.filter(
        ~Amazona.id.in_(subconsulta_cobros_mes_actual)
    ).all()

    return amazonas_sin_cobro


def obtener_amazona(cobro_id):
    """Obtener el amazona asociado al cobro."""

    return Amazona.query.get(obtener_cobro(cobro_id=cobro_id).amazona_id)