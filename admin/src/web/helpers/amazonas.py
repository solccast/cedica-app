from src.web.helpers.documentos import documents_form, list_documents
from src.web.helpers.validators import validar_propuesta_institucional
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo import obtener_miembros_puesto_laboral
from src.core.amazonas import buscar_por_tipo, get_propuestas_laborales, list_amazonas
from src.core.horses.services.services import get_caballos
from flask import request, session
from src.core.users.services import services
from .utils.file_handler import get_json_data_by


def get_profesionales():
    profesores_terapeutas = obtener_miembros_puesto_laboral(PuestoLaboral.PROFESOR_DE_EQUITACION)
    profesores_terapeutas += obtener_miembros_puesto_laboral(PuestoLaboral.TERAPEUTA)
    conductores = obtener_miembros_puesto_laboral(PuestoLaboral.CONDUCTOR)
    auxiliares = obtener_miembros_puesto_laboral(PuestoLaboral.AUXILIAR_DE_PISTA)
    profesionales = {
        "Profesor/a o Terapeuta": profesores_terapeutas,
        "Conductor/a del Caballo": conductores,
        "Auxiliar de Pista": auxiliares,
        "propuesta_institucional": get_propuestas_laborales(),
        "Caballos": get_caballos if not None else []
    }
    return profesionales

def amazon_form():
    diagnostics = []
    # Obtengo datos de Selects.
    diagnostics = get_json_data_by("posible-diagnostic.json", "afecciones") #Podría ser Enum
    provinces =  get_json_data_by("localities-and-provinces.json", None)
    profesionales = get_profesionales()
    kwargs = {
    "diagnostics": diagnostics,
    "provinces": provinces.keys(),
    "localities": [comuna for sublist in provinces.values() for comuna in sublist],
    "localities_dict": provinces,   # El diccionario completo que tiene provincias y localidades
    "profesionales": profesionales,
    "data": documents_form(),
    "docs": list_documents(num_page=1),
    }
    return kwargs


def list_amazons(num_page):
    return list_amazonas(num_page=num_page, per_page=5)


def filter_by(nombre, num_page, per_page, tipo, orden):
    filtered = buscar_por_tipo(tipo=tipo, valor=nombre, num_page=num_page, per_page=per_page, orden=orden)
    return filtered


def list_and_filters():
    return { "seeker_options": ["Nombre", "Apellido", "DNI", "Profesionales que lo atienden"] }


def filtros_validos(match_string, category, order):
    return category != "Seleccionar tipo" and match_string and (order =='asc' or order == 'desc')



def get_data_by_amazona():
    return {    #Columna de la derecha referencia al name de cada atr. del form
    "nombre": request.form.get("first-name"),
    "apellido": request.form.get("last-name"),
    "dni": request.form.get("dni"),
    "edad": request.form.get("edad"),
    "provincia_nacimiento": request.form.get("province-born"),
    "localidad_nacimiento": request.form.get("locality-born"),
    "numero_personal": request.form.get("personal-phone"),
    "numero_de_emergencia": request.form.get("emergency-phone"),
    "calle_dir": request.form.get("address-street"),
    "codigo_postal": request.form.get("zip"),
    "nro_casa_dir": request.form.get("number-house"),
    "nro_dpto": request.form.get("flat-number"),
    "provincia_actual": request.form.get("province-now"),
    "localidad_actual": request.form.get("locality-now"),
    "posee_beca": request.form.get("beca-option") == "yes",
    "beca_observaciones": request.form.get("beca-observaciones"),
    "porcentaje_beca": request.form.get("beca-percentage"),
    "certificado_discapacidad": request.form.get("select-disc-option") == 'yes',
    "tipo_disc": request.form.get("tipo-disc"),
    "diagnostico_disc": request.form.get("selectField-diagnostic"),
    "descripcion_diagnostico": request.form.get("description_diagnostic"),
    "posee_asignacion": request.form.get("posee-asignacion") == 'yes',
    "auh": request.form.get("auh") == 'yes',
    "auh_disc": request.form.get("auh-disc") == 'yes',
    "au_ayuda_escolar": request.form.get("au-ayuda-escolar") == 'yes',
    "posee_pension": request.form.get("selectOption") == 'yes',
    "tipo_pension": request.form.get("pension-tipo"),
    "obra_social": request.form.get("socialSecurity"),
    "nro_afiliado": request.form.get("affiliateNumber"),
    "curatela": request.form.get("curatela"),
    "curatela_observaciones": request.form.get("observations"),
    "nombre_escuela": request.form.get("schoolName"),
    "direccion_escuela": request.form.get("schoolAddress"),
    "telefono_escuela": request.form.get("schoolPhone"),
    "grado_actual": request.form.get("schoolGrade"),
    "observaciones_escolares": request.form.get("schoolObservations"),
    "profesionales_asociados": request.form.get("professionals"),
    "parentesco": request.form.get("relationship"),
    "nombre_pariente": request.form.get("firstName-parent"),
    "apellido_pariente": request.form.get("lastName-parent"),
    "dni_pariente": request.form.get("dni-parent"),
    "domicilio_pariente": request.form.get("address-parent"),
    "numero_celular_pariente": request.form.get("phone-actual"),
    "mail_pariente": request.form.get("email"),
    "nivel_escolar_alcanzado": request.form.get("educationLevel"),
    "ocupacion_pariente": request.form.get("occupation"),
    "trabajo_profesion": request.form.get("institutionWork"),
    "condicion": request.form.get("condition"),
    "sede": request.form.get("location"),
    "dias_de_trabajo": request.form.getlist("workDays[]"),
    "profesor_terapeuta": request.form.get("teacher"),
    "conductor_de_caballo": request.form.get("horseConductor"),
    "auxiliar_de_pista": request.form.get("trackAssistant"),
    }


def validate_fields_in_amazon_form(amazona, campos):
    def existe_contenido(amazona, campos):
        return all(amazona.get(campo) not in [None, ""] for campo in campos)

    campos_a_validar = ["nombre", "apellido", "dni", "edad", "provincia_nacimiento",
                        "localidad_nacimiento", "numero_personal", "provincia_actual",
                        "localidad_actual", "posee_beca", "posee_asignacion",
                        "posee_pension", "obra_social", "dias_de_trabajo"]
    #  Validación para verificar que no estén vacíos o que sean None
    existe_contenido = lambda campos_a_validar, amazona: all(amazona.get(campo) for campo in campos_a_validar)
    not_empty_neccesary_fields = validar_propuesta_institucional(amazona.get("trabajo_profesion")) and existe_contenido(amazona, campos_a_validar)

    return not_empty_neccesary_fields and amazona["edad"] > 0 


def validate_fields(amazona):
    """Valido form de edición/creación de amazonas"""
    try:
        validate_fields_in_amazon_form(amazona=amazona)
    except Exception:
        raise("Error validando los campos de la amazona ingresada")


def gestionar_permisos():
    """ Gestiono permisos en el módulo de amazonas"""
    user = session.get("user")
    permisos = services.obtener_permisos_usuario(user)
    #Si es de tipo técnica o admin tiene habilitadas todas las funcionalidades
    user_actual = services.obtener_usuario_email(user)
    rol_valido = user_actual.rol.nombre == "Técnica" or services.es_system_admin(user_actual.email) 
    return {
    "permisos": permisos,
    "valid_role": rol_valido,
    "system_admin":rol_valido   
    }