import re
from src.core.amazonas.amazonas import Propuesta_Institucional
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo import find_miembro_by_id, obtener_miembros_puesto_laboral
from src.core.amazonas import buscar_por_tipo, get_propuestas_laborales
from src.core.horses.services.services import get_caballos, obtener_caballo_id
from .utils.file_handler import get_json_data_by
from flask import request, flash


def get_profesionales():
    profesores_terapeutas = obtener_miembros_puesto_laboral(PuestoLaboral.PROFESOR_DE_EQUITACION)
    profesores_terapeutas += obtener_miembros_puesto_laboral(PuestoLaboral.TERAPEUTA)
    conductores = obtener_miembros_puesto_laboral(PuestoLaboral.CONDUCTOR)
    auxiliares = obtener_miembros_puesto_laboral(PuestoLaboral.AUXILIAR_DE_PISTA)
    return {
        "Profesor/a o Terapeuta": profesores_terapeutas,
        "Conductor/a del Caballo": conductores,
        "Auxiliar de Pista": auxiliares,
        "Propuesta_institucional": get_propuestas_laborales(),
        "Caballos": get_caballos() if get_caballos else []
    }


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
    }
    return kwargs


def filter_by(nombre, num_page, tipo, orden):
    filtered = buscar_por_tipo(tipo=tipo, valor=nombre, num_page=num_page, orden=orden)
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
    "posee_pension": request.form.get("pension-opt") == 'yes',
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
    "tiene_deuda": request.form.get("has_debt") == 'yes',
    "condicion": request.form.get("condition"),
    "sede": request.form.get("location"),
    "dias_de_trabajo": request.form.getlist("workDays[]"),
    "profesor_terapeuta_id": request.form.get("teacher"),
    "conductor_caballo_id": request.form.get("horseConductor"),
    "caballo_id": request.form.get("horse"),
    "auxiliar_pista_id": request.form.get("trackAssistant"),
    }


def check_length_of_fields(amazona):
    fields_length_limits = {
        200: ["provincia_nacimiento", "localidad_nacimiento", "numero_personal", "provincia_actual", "localidad_actual", "obra_social"],
        100: ["nombre", "apellido", "trabajo_profesion"],
        50: ["dni", "trabajo_profesion"]
    }

    for length_limit, fields in fields_length_limits.items():
        for field in fields:
            if len(amazona[field]) > length_limit:
                name_field = field.replace("_", " ")
                flash(f"El campo: {name_field} no puede tener más de {length_limit} caracteres.", "warning")
                raise


def validate_fields_in_amazon_form(amazona):
    """Valido que los campos ingresados sean validos en mi esquema de BBDD y lógica"""
    exist_fields = ["nombre", "apellido", "dni", "edad", "provincia_nacimiento",
                    "localidad_nacimiento", "numero_personal", "provincia_actual",
                    "localidad_actual", "posee_beca", "posee_asignacion", "posee_pension",
                    "obra_social", "trabajo_profesion", "tiene_deuda"]
    for field in exist_fields:
        if amazona[field] == None:
            name_field = field.replace("_", " ")
            flash(f"El campo: {name_field} es necesario que sea ingresado.", "warning")
            raise
        
    is_valid_age = amazona["edad"] != None and int(amazona["edad"]) > 17 and len(amazona["edad"]) < 3
    if not is_valid_age:
        flash('La edad ingresada debe ser mayor o igual a 18 años', "warning")
        raise
    work = amazona.get("trabajo_profesion")
    if not work or work not in Propuesta_Institucional.valores():
        flash('La propuesta ingresada debe ser una de las ofrecidas en el sistema.', "warning")
        raise
    horse = request.form.get("horse")
    if not horse or not obtener_caballo_id(horse):
        flash('El caballo asociado debe estar registrado en el sistema.', "warning")
        raise
    track_assist = request.form.get("trackAssistant")
    if not track_assist or not find_miembro_by_id(track_assist):
        flash('El asistente de pista asociado debe estar registrado en el sistema.', "warning")
        raise
    horse_conductor = request.form.get("horseConductor")
    if not horse_conductor or not find_miembro_by_id(horse_conductor):
        flash('El conductor de caballo asociado debe estar registrado en el sistema.', "warning")
        raise
    teacher = request.form.get("teacher")
    if not teacher or not find_miembro_by_id(teacher):
        flash('El terapeuta asociado debe estar registrado en el sistema.', "warning")
        raise
    pattern = r'^[0-9\s\-]+$'
    if not re.match(pattern, amazona["numero_personal"]):
        flash("El número de teléfono solo puede contener dígitos, espacios y guiones.", "warning")
        raise 

    # Valido longitud de campos obligatorios
    check_length_of_fields(amazona)