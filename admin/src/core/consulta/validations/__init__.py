from src.core.consulta.models.consulta import EstadoConsulta

def validar_comentario(comentario):
    """
    Valida que el comentario no sobrepase el máximo de caracteres permitidos.
    """

    if len(comentario) > 500:
        raise Exception('El comentario no puede tener más de 500 caracteres')
    

def validar_estado(estado):
    """
    Valida que el estado sea un valor válido.
    """
    if not estado:
        raise Exception('El estado no puede estar vacío')
    if not hasattr(EstadoConsulta, estado):
        raise Exception('El estado no es válido')    


def validar_actualizar_consulta(data):
    """
    Valida que los datos para actualizar una consulta sean correctos.
    """
    if 'comment' in data:
        validar_comentario(data['comment'])

    validar_estado(data['status'])


def validar_cambio_de_estado(current_status, new_status):
    """
    Valida que la transición de estados sea correcta.
    """

    transiciones_validas = {
        EstadoConsulta.PENDIENTE: [EstadoConsulta.EN_PROCESO],
        EstadoConsulta.EN_PROCESO: [EstadoConsulta.FINALIZADA],
        EstadoConsulta.FINALIZADA: []
    }

    if new_status not in transiciones_validas[current_status]:
        raise Exception('No es posible realizar el cambio de estado de la consulta.')
