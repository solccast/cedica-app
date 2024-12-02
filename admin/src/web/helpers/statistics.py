
from src.core.equipo import count_members_by_condition, count_total_members
from src.core.users.models.usuario import Usuario
from src.core.equipo.miembro import Condicion, Miembro
from src.core.amazonas import get_by_discapacidad, get_by_job_ranking, get_becados, get_total, get_pensionados_total, get_by_deuda, get_by_obra_social
from src.core.users.services.services import count_users_by_condition, count_total_users
from src.core.horses.services.services import count_total_horses


def get_data():
    """Retorna los datos correspondientes a los gráficos y reportes"""
    discapacidades = get_disc_by_JA()
    becados = get_JA_by_grant()
    trabajos_ranking = get_job_ranking_by_JA()

    return {"discapacidades": discapacidades,
            "miembros_becados": {"Becados": becados[0], "No Becados": becados[1]},
            "trabajos": trabajos_ranking}


def get_disc_by_JA():
    discapacidades = (get_by_discapacidad())
    return {tipo: count for tipo, count in discapacidades}


def get_job_ranking_by_JA():
    """Ranking de las propuestas de trabajo más solicitadas"""
    trabajos_ranking = (get_by_job_ranking())
    return {trabajo: count for trabajo, count in trabajos_ranking}


def get_JA_by_grant():
    """Obtenemos tanto el número de J/A becados como de no becados en una sola consulta.
    Result[0]: Cantidad de becados.
    Result[1]: Cantidad de no becados.
    """
    beca_data = (get_becados())
    return [beca_data.becados, beca_data.no_becados]


def users_and_horses_data():
    """Obtengo data referida a usuarios, miembros y equinos para mostrar en el módulo estadísticas"""
    # Total de equinos registrados
    total_equinos = count_total_horses()
    # Total de usuarios registrados y los activos
    total_usuarios = count_total_users()
    usuarios_activos = count_users_by_condition(Usuario.bloqueado == False)
    # Total de miembros registrados y los becados
    total_miembros = count_total_members()
    miembros_condicion = count_members_by_condition(Miembro.condicion == Condicion.PERSONAL_RENTADO)
    return {
        "total_equinos": total_equinos,
        "total_usuarios": total_usuarios,
        "usuarios_activos": usuarios_activos,
        "total_miembros": total_miembros,
        "miembros_condicion": miembros_condicion,
    }


def obtener_pensionadas_y_no_pensionadas(total_amazonas):
    """Obtiene la cantidad y el porcentaje de amazonas pensionadas y no pensionadas."""
    pensionadas = get_pensionados_total()
    no_pensionadas = total_amazonas - pensionadas
    porcentaje_pensionadas = (pensionadas / total_amazonas * 100) if total_amazonas > 0 else 0
    return {
        'pensionadas': {'cantidad': pensionadas, 'porcentaje': round(porcentaje_pensionadas, 2)},
        'no_pensionadas': no_pensionadas
    }


def obtener_amazonas_por_obra_social(total_amazonas):
    """Obtiene la cantidad y porcentaje de amazonas por cada obra social."""
    obras_sociales = get_by_obra_social()
    porcentaje_obra_social = {
        obra: (count / total_amazonas * 100) if total_amazonas > 0 else 0 for obra, count in obras_sociales
    }
    return {
        'obra_sociales': obras_sociales,
        'porcentaje_obra_social': porcentaje_obra_social
    }


def obtener_deudoras_y_no_deudoras(total_amazonas):
    """Obtiene la cantidad y el porcentaje de amazonas deudoras y no deudoras."""
    deudoras = get_by_deuda()
    porcentaje_deudoras = (deudoras / total_amazonas * 100) if total_amazonas > 0 else 0
    return {
        'deudoras': {'cantidad': deudoras, 'porcentaje': round(porcentaje_deudoras, 2)},
        'no_deudoras': total_amazonas - deudoras
    }


def get_amazonas_stats():
    """Compone los datos de amazonas combinando las funciones auxiliares."""
    total_amazonas = get_total()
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