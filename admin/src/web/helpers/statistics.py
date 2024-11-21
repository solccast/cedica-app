
from src.core.horses.models.horse import Caballo
from src.core.users.models.usuario import Usuario
from sqlalchemy import func, desc
from src.core.amazonas.amazonas import db, Amazona, Propuesta_Institucional
from src.core.equipo.miembro import Condicion, Miembro


def get_data():
    """Retorna los datos correspondientes a los gráficos y reportes"""
    discapacidades = (
        db.session.query(Amazona.tipo_disc, func.count(Amazona.id))
        .filter(Amazona.certificado_discapacidad == True)
        .group_by(Amazona.tipo_disc)
        .all()
    )
    discapacidades_dict = {tipo: count for tipo, count in discapacidades}

    # 2. Cantidad de J&A becados
    becados = db.session.query(func.count(Amazona.id)).filter_by(posee_beca=True).scalar()
    no_becados = db.session.query(func.count(Amazona.id)).filter_by(posee_beca=False).scalar()

    # Calcula los porcentajes y actualiza el diccionario en una sola línea
    total_miembros = becados + no_becados

    # Usamos lambda para el cálculo del porcentaje con protección contra división por cero
    porcentaje = lambda parte: (parte / total_miembros * 100) if total_miembros > 0 else 0

    # 3. Ranking de las propuestas de trabajo más solicitadas
    
    trabajos_ranking = (
        db.session.query(Amazona.trabajo_profesion, func.count(Amazona.id))
        .filter(Amazona.trabajo_profesion.in_(Propuesta_Institucional.valores()))
        .group_by(Amazona.trabajo_profesion)
        .order_by(desc(func.count(Amazona.id)))
        .all()
    )
    trabajos_ranking_dict = {trabajo: count for trabajo, count in trabajos_ranking}
    stats = {"discapacidades": discapacidades_dict,
            "miembros_becados": {"Becados": becados, "No Becados": no_becados},
            "trabajos": trabajos_ranking_dict
            }
    stats.update(first_data_rows()) # Uno datos de función con más valores estadísticos
    return stats


def first_data_rows():
    """Obtengo data"""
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


def  amazon_data():
    """Obtengo datos que no serán procesados cómo JSON"""
    # 6. Cantidad y porcentaje de amazonas pensionadas
    total_amazonas = db.session.query(func.count(Amazona.id)).scalar()
    pensionadas = db.session.query(func.count(Amazona.id)).filter_by(posee_pension=True).scalar()
    no_pensionadas = total_amazonas - pensionadas
    porcentaje_pensionadas = (pensionadas / total_amazonas * 100) if total_amazonas > 0 else 0

    # 7. Cantidad y porcentaje de amazonas por cada obra social
    obra_sociales = db.session.query(Amazona.obra_social, func.count(Amazona.id)).group_by(Amazona.obra_social).all()
    porcentaje_obra_social = {obra: (count / total_amazonas * 100) if total_amazonas > 0 else 0 for obra, count in obra_sociales}
    # 8. Total de amazonas que son deudoras y las que no lo son

    deudoras = db.session.query(func.count(Amazona.id)).filter_by(tiene_deuda=True).scalar()
    no_deudoras = total_amazonas - deudoras
    porcentaje_deudoras = (deudoras / total_amazonas * 100) if total_amazonas > 0 else 0
    return {'pensionadas': {'cantidad': pensionadas, 'porcentaje': round(porcentaje_pensionadas, 2)},
            'no_pensionadas': no_pensionadas,
            'obra_sociales': obra_sociales,
            'porcentaje_obra_social':porcentaje_obra_social,
            'deudoras': {'cantidad': deudoras, 'porcentaje': round(porcentaje_deudoras, 2)},
            'no_deudoras': no_deudoras,
            }


def check_perms(perm):
    """Chequeo permisos correspondientes para acceder al panel de estadísticas
       En caso de ser administrador heredaría ja_index/ja_show"""
    return ('ja_show' in perm or 'ja_index' in perm)