from src.core.database import db
from datetime import datetime
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import asc, desc
from src.core.cobros.models.cobro import Cobro
from src.core.users.models.usuario import Usuario

"""Creación de un cobro."""
def crear_cobro(data):
    try:
        """Creación del cobro."""
        cobro = Cobro(
            fecha_pago=datetime.now(),
            medio_pago=data['medio_pago'],
            monto=data['monto'],
            observaciones=data['observaciones'],
            esta_al_dia=data['esta_al_dia'],
            recibido_por_id=data['recibido_por_id']
        )

        """Almacenamiento del cobro en la BD."""
        db.session.add(cobro)
        db.session.commit()
        return {"mensaje": "Cobro registrado exitosamente."}
    
    except SQLAlchemyError as error:
        """Manejo del error en caso que la BD falle."""
        db.session.rollback()
        return {"error": f"Error al registrar el cobro: {str(error)}."}
    

"""Obtener cobros con búsqueda, ordenamiento y paginación."""
def obtener_cobros(query_params):

    """Obtención de todos los cobros junto con el usuario que recibe el dinero."""
    query = Cobro.query.join(Usuario, Cobro.recibido_por_id == Usuario.id)

    """Búsqueda opcional de los cobros por fecha, chequeando que no esté vacío."""
    if 'fecha_inicio' in query_params and query_params['fecha_inicio'] and 'fecha_fin' in query_params and query_params['fecha_fin']:
        fecha_inicio = query_params['fecha_inicio']
        fecha_fin = query_params['fecha_fin']
        query = query.filter(Cobro.fecha_pago.between(fecha_inicio, fecha_fin))

    """Búsqueda opcional de los cobros por medio de pago, chequeando que no esté vacío."""
    if 'medio_pago' in query_params and query_params['medio_pago']:
        query = query.filter_by(medio_pago=query_params['medio_pago'])

    """Búsqueda opcional de los cobros por nombre del usuario que lo recibe, chequeando que no esté vacío."""
    if 'nombre_recibido_por' in query_params and query_params['nombre_recibido_por']:
        query = query.filter(Usuario.nombre.ilike(f"%{query_params['nombre_recibido_por']}%"))

    """Búsqueda opcional de los cobros por apellido del usuario que lo recibe, chequeando que no esté vacío."""
    if 'apellido_recibido_por' in query_params and query_params['apellido_recibido_por']:
        query = query.filter(Usuario.apellido.ilike(f"%{query_params['apellido_recibido_por']}%"))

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
    Paginación de la respuesta usando 25 registros por página, error_out=false indica que si no existe
    la página mencionada no se debe generar un error sino retornar una lista vacía.
    """
    cobros_paginados = query.paginate(page=pagina, per_page=25, error_out=False)

    """Retorno de los cobros paginados."""
    return cobros_paginados