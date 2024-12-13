
import re
from src.core.equipo.validations import validar_formato_email
from src.core.amazonas import get_by_dni
from src.core.equipo.miembro import PuestoLaboral
from src.core.equipo import obtener_miembro_por_id_y_puesto
from src.core.horses.services.services import obtener_caballo_id
from src.core.amazonas.amazonas import Propuesta_Institucional


class ValidationError(Exception):
    """Excepción personalizada para errores de validación."""
    pass


def check_length_of_fields(amazona):
    """
    Verifica que los campos de un modelo amazona no excedan los límites de longitud especificados.
    
    :param amazona: Diccionario o instancia del modelo Amazona con los datos a verificar.
    :raises ValidationError: Si algún campo excede el límite de longitud permitido.
    """
    fields_length_limits = {
        200: ["provincia_nacimiento", "localidad_nacimiento", "numero_personal", "numero_de_emergencia", "calle_dir", "provincia_actual", "localidad_actual", "beca_observaciones", "obra_social", "tipo_disc", "diagnostico_disc", "descripcion_diagnostico", "tipo_pension", "nro_afiliado", "curatela", "curatela_observaciones", "profesionales_asociados"],
        100: ["nombre", "apellido", "trabajo_profesion", "observaciones_escolares", "parentesco", "nombre_pariente", "apellido_pariente", "domicilio_pariente"],
        50: ["dni", "trabajo_profesion", "nombre_escuela", "direccion_escuela", "telefono_escuela", "grado_actual", "dni_pariente", "numero_celular_pariente", "domicilio_pariente", "numero_celular_pariente", "ocupacion_pariente", "trabajo_profesion", "condicion"],
        40: ["sede"],
        30: ["mail_pariente", "nivel_escolar_alcanzado"],
        10: ["codigo_postal", "nro_casa_dir", "nro_dpto", "dni_pariente"],
        3: ["porcentaje_beca"]
    }

    for length_limit, fields in fields_length_limits.items():
        for field in fields:
            value = amazona.get(field)  # Obtiene el valor del campo, o None si no existe
            if value is not None:  # Ignora campos nulos o None
                if len(value) > length_limit:
                    name_field = field.replace("_", " ")
                    raise ValidationError(
                        f"El campo '{name_field}' no puede tener más de {length_limit} caracteres.")



def validate_fields_in_amazon_form(amazona, edit=False):
    """Valida que los campos ingresados sean válidos."""
    required_fields = ["nombre", "apellido", "dni", "edad", "provincia_nacimiento", "calle_dir",
                    "localidad_nacimiento", "numero_personal", "provincia_actual", "nro_casa_dir",
                    "localidad_actual", "obra_social", "trabajo_profesion", "profesor_terapeuta_id",
                    "conductor_caballo_id", "auxiliar_pista_id"]
    for field in required_fields:
        if not amazona.get(field):
            print(amazona.get(field))
            print(field)
            raise ValidationError(f"El campo '{field.replace('_', ' ')}' es obligatorio.")

    validar_tipos_enteros(amazona, ["dni", "edad","profesor_terapeuta_id","conductor_caballo_id", "auxiliar_pista_id", "caballo_id"])

    edad = amazona.get("edad")
    if not edad or not (18 <= int(edad) <= 99):  # Validación más clara del rango de edad
        raise ValidationError("La edad debe ser un número entre 18 y 99.")
    if not edad or not (18 <= int(edad) <= 99):  # Validación más clara del rango de edad
        raise ValidationError("La edad debe ser un número entre 18 y 99.")
    mail_pariente = amazona.get("mail_pariente")
    if mail_pariente and not validar_formato_email(mail_pariente):
        raise ValidationError('El mail del pariente ingresado debe tener un formato válido.')
    work = amazona.get("trabajo_profesion")
    if not work or work not in Propuesta_Institucional.valores():
        raise ValidationError('La propuesta ingresada debe ser una de las ofrecidas en el sistema.')
    validar_dni(amazona, edit)
    horse = obtener_caballo_id(amazona.get("caballo_id"))
    if not horse:
        raise ValidationError('El caballo asociado debe estar registrado en el sistema.')
    track_assist = obtener_miembro_por_id_y_puesto(PuestoLaboral.AUXILIAR_DE_PISTA, amazona.get("auxiliar_pista_id"))
    if not track_assist:
        print(f"ANTES DE LANZARSE LA EXCPECION EL ID ES:{amazona.get("auxiliar_pista_id")} Y ")
        raise ValidationError('El asistente de pista asociado debe estar registrado en el sistema.')
    horse_conductor = obtener_miembro_por_id_y_puesto(PuestoLaboral.CONDUCTOR, amazona.get("conductor_caballo_id"))
    if not horse_conductor:
        raise ValidationError('El conductor de caballo asociado debe estar registrado en el sistema.')
    teacher = obtener_miembro_por_id_y_puesto(PuestoLaboral.PROFESOR_DE_EQUITACION, amazona.get("profesor_terapeuta_id"))
    if not teacher:
        raise ValidationError('El terapeuta asociado debe estar registrado en el sistema.')
    pattern = r'^[0-9\s\-]+$'
    if not re.match(pattern, amazona["numero_personal"]):
        raise ValidationError("El número de teléfono solo puede contener dígitos, espacios y guiones.")

    # Valido longitud de campos obligatorios
    check_length_of_fields(amazona)


def validar_tipos_enteros(amazona, data):
    """
    Valida los campos de tipo Integer en el modelo, permitiendo valores como string que representen enteros.
    :param data: Lista con los campos a validar.
    :return: Lista de errores si los tipos no coinciden; lista vacía si todo es válido.
    """
    for valor in data:
        if amazona.get(valor) is not None:  # Ignora valores nulos
            try:
                int(amazona.get(valor))
            except Exception:
                raise ValidationError(f"El campo '{valor}' debe ser un entero válido (actual: '{valor}').")
            

def validar_dni(amazona, edit):
    amazon_by_dni = get_by_dni(amazona.get("dni"))
    if amazon_by_dni:
        if not edit:
            raise ValidationError('El dni ingresado ya se encuentra registrado en el sistema.')

                
