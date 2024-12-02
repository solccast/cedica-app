
from src.core.horses.models.horse import Caballo
from src.core.users.models.usuario import Usuario
from sqlalchemy import func, desc, case
from src.core.amazonas.amazonas import db, Amazona, Propuesta_Institucional
from src.core.equipo.miembro import Condicion, Miembro


def get_data():
    """Retorna los datos correspondientes a los gráficos y reportes"""
    discapacidades = get_disc_by_JA()
    becados = get_JA_by_grant()
    trabajos_ranking = get_job_ranking_by_JA()

    return {"discapacidades": discapacidades,
            "miembros_becados": {"Becados": becados[0], "No Becados": becados[1]},
            "trabajos": trabajos_ranking}


def get_disc_by_JA():
    discapacidades = (
        db.session.query(Amazona.tipo_disc, func.count(Amazona.id))
        .filter(Amazona.certificado_discapacidad == True)
        .group_by(Amazona.tipo_disc)
        .all()
    )
    
    return {tipo: count for tipo, count in discapacidades}


def get_job_ranking_by_JA():
    """Ranking de las propuestas de trabajo más solicitadas"""
    trabajos_ranking = (
    db.session.query(Amazona.trabajo_profesion, func.count(Amazona.id))
    .filter(Amazona.trabajo_profesion.in_(Propuesta_Institucional.valores()))
    .group_by(Amazona.trabajo_profesion)
    .order_by(desc(func.count(Amazona.id)))
    .all()
    )
    return {trabajo: count for trabajo, count in trabajos_ranking}


def get_JA_by_grant():
    """Obtenemos tanto el número de J/A becados como de no becados en una sola consulta.
    Result[0]: Cantidad de becados.
    Result[1]: Cantidad de no becados.
    """
    beca_data = (
    db.session.query(
        func.sum(case((Amazona.posee_beca == True, 1), else_=0)).label('becados'),
        func.sum(case((Amazona.posee_beca == False, 1), else_=0)).label('no_becados')
    ).one()
    )
    return [beca_data.becados, beca_data.no_becados]


def users_and_horses_data():
    """Obtengo data referida a usuarios, miembros y equinos para mostrar en el módulo estadísticas"""
    # Total de equinos registrados
    total_equinos = db.session.query(func.count(Caballo.id)).scalar()
    # Total de usuarios registrados y los activos
    total_usuarios = db.session.query(func.count(Usuario.id)).scalar()
    usuarios_activos = db.session.query(func.count(Usuario.id)).filter(Usuario.bloqueado == False).scalar()
    # Total de miembros registrados y los becados
    total_miembros = db.session.query(func.count(Miembro.id)).scalar()
    miembros_condicion = db.session.query(func.count(Miembro.id)).filter(Miembro.condicion == Condicion.PERSONAL_RENTADO).scalar()
    return {
        "total_equinos": total_equinos,
        "total_usuarios": total_usuarios,
        "usuarios_activos": usuarios_activos,
        "total_miembros": total_miembros,
        "miembros_condicion": miembros_condicion,
    }


def obtener_total_amazonas():
    """Obtiene el total de amazonas."""
    return db.session.query(func.count(Amazona.id)).scalar()

def obtener_pensionadas_y_no_pensionadas(total_amazonas):
    """Obtiene la cantidad y el porcentaje de amazonas pensionadas y no pensionadas."""
    pensionadas = db.session.query(func.count(Amazona.id)).filter_by(posee_pension=True).scalar()
    no_pensionadas = total_amazonas - pensionadas
    porcentaje_pensionadas = (pensionadas / total_amazonas * 100) if total_amazonas > 0 else 0
    return {
        'pensionadas': {'cantidad': pensionadas, 'porcentaje': round(porcentaje_pensionadas, 2)},
        'no_pensionadas': no_pensionadas
    }


def obtener_amazonas_por_obra_social(total_amazonas):
    """Obtiene la cantidad y porcentaje de amazonas por cada obra social."""
    obra_sociales = db.session.query(Amazona.obra_social, func.count(Amazona.id)).group_by(Amazona.obra_social).all()
    porcentaje_obra_social = {
        obra: (count / total_amazonas * 100) if total_amazonas > 0 else 0 for obra, count in obra_sociales
    }
    return {
        'obra_sociales': obra_sociales,
        'porcentaje_obra_social': porcentaje_obra_social
    }


def obtener_deudoras_y_no_deudoras(total_amazonas):
    """Obtiene la cantidad y el porcentaje de amazonas deudoras y no deudoras."""
    deudoras = db.session.query(func.count(Amazona.id)).filter_by(tiene_deuda=True).scalar()
    no_deudoras = total_amazonas - deudoras
    porcentaje_deudoras = (deudoras / total_amazonas * 100) if total_amazonas > 0 else 0
    return {
        'deudoras': {'cantidad': deudoras, 'porcentaje': round(porcentaje_deudoras, 2)},
        'no_deudoras': no_deudoras
    }


def get_amazonas_stats():
    """Compone los datos de amazonas combinando las funciones auxiliares."""
    total_amazonas = obtener_total_amazonas()
    datos_pensionadas = obtener_pensionadas_y_no_pensionadas(total_amazonas)
    datos_obra_social = obtener_amazonas_por_obra_social(total_amazonas)
    datos_deudoras = obtener_deudoras_y_no_deudoras(total_amazonas)
    data_by_users = users_and_horses_data()
    return {
        **datos_pensionadas,
        **datos_obra_social,
        **datos_deudoras,
        **data_by_users
    }


def check_perms(perm):
    """Chequeo permisos correspondientes para acceder al panel de estadísticas"""
    return ('ja_show' in perm or 'ja_index' in perm)