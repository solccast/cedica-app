from re import match
from src.core.equipo import Condicion, PuestoLaboral, Profesion
from src.core import equipo
from src.core.payments.validations.validations import validar_fecha


def validar_profesion(nombre_profesion):
    """
    Valida que la profesion sea una de las profesiones definidas en el enum Profesion
    """
    return hasattr(Profesion, nombre_profesion)


def validar_puesto_laboral(nombre_puesto):
    """
    Valida que el puesto laboral sea uno de los puestos laborales definidos en el enum PuestoLaboral
    """
    return hasattr(PuestoLaboral, nombre_puesto)


def validar_condicion(nombre_condicion):
    """
    Valida que la condicion sea una de las condiciones definidas en el enum Condicion
    """
    return hasattr(Condicion, nombre_condicion)


def validar_email(email):
    """
    Verifica que el email del nuevo miembro no se encuentre actualmente en la base de datos
    """
    return not bool(equipo.find_miembro_by_email(email))


def corregir_fecha(fecha):
    """
    Setea la fecha a None si es una cadena vacia
    """
    if  fecha == "":
        fecha = None

    return fecha


def verificar_dni(dni):
    """
    Verifica que el dni del nuevo miembro no se encuentre actualmente en la base de datos
    """
    return not bool(equipo.find_miembro_by_dni(dni))


def validar_dni(dni):
    """
    Valida que el dni sea un número entero y tenga la longitud correcta
    """
    return dni.isdigit() and  len(dni) == 8


def validar_fechas_inicio_cese(fecha_inicio, fecha_cese):
    """
    Valida que la fecha de inicio sea menor a la fecha de cese
    """
    if fecha_inicio is not None and fecha_cese is not None:
        return fecha_inicio < fecha_cese
    return True
    

def validar_formato_email(email):
    """
    Valida que el email tenga el formato correcto y que no exceda la longitud permitida.
    """
    if len(email) > 254:  # Longitud total del email
        return False

    # Dividir en parte local y dominio
    partes = email.split('@')
    if len(partes) != 2:
        return False

    parte_local, dominio = partes
    if len(parte_local) > 64 or len(dominio) > 255:
        return False

    # Validar formato general
    return bool(match(
        r"^[(a-z0-9\-\.)]+@[(a-z0-9\-\.)]+\.[(a-z)]{2,15}$",
        email.lower(),
    ))


def validar_numero_telefono(telefono):
    """
    Valida que el número de teléfono tenga el formato correcto
    """
    return bool(match(
        "^\d{10}$",
        telefono,
    ))

def validar_campos_obligatorios(data, campos_opcionales=[]):
    """
    Verifica que ninguno de los campos obligatorios sea None o una cadena vacía, exceptúa los campos opcionales.
    """
    for key, value in data.items():
        if key not in campos_opcionales and (value is None or value == ""):
            raise ValueError(f"Campo obligatorio faltante: {key}")  
    return True


def validar_nombre(nombre):
    """
    Valida que el nombre no sea una cadena vacía y no supere la cantidad máxima de caracteres.
    """
    return nombre != "" and len(nombre) <= 120


def validar_apellido(apellido):
    """
    Valida que el apellido no sea una cadena vacía y no supere la cantidad máxima de caracteres.
    """
    return apellido != "" and len(apellido) <= 120


def validar_domicilio(domicilio):
    """
    Valida que el domicilio no sea una cadena vacía.
    """
    return domicilio != "" and len(domicilio) <= 255


def validar_localidad(localidad):
    """
    Valida que la localidad no sea una cadena vacía.
    """
    return localidad != "" and len(localidad) <= 120


def validar_obra_social(obra_social):
    """
    Valida que la obra social no supere la cantidad máxima de caracteres.
    """
    return obra_social == "" or len(obra_social) <= 120


def validar_numero_afiliado(nro_afiliado):
    """
    Valida que el número de afiliado sea un número entero.
    """
    return nro_afiliado.isdigit() 


def validar_crear_miembro(data):
    """
    Validaciones para la creación de un nuevo miembro.
    """

    validar_campos_obligatorios(data, campos_opcionales=["fecha_cese"])

    if not verificar_dni(data['dni']):
        raise ValueError("El DNI ya está registrado.")
    
    if not validar_dni(data['dni']):
        raise ValueError("El DNI no tiene un formato válido (8 dígitos).")

    if not validar_formato_email(data['email']):
        raise ValueError("El email no tiene un formato válido.")

    if not validar_email(data['email']):
        raise ValueError("El email ya está registrado.")
    
    if not validar_nombre(data['nombre']) or not validar_nombre(data['apellido']):
        raise ValueError("El nombre es obligatorio y no debe superar los 120 caracteres.")

    if not validar_apellido(data['apellido']) or not validar_apellido(data['apellido']):
        raise ValueError("El apellido es obligatorio y no debe superar los 120 caracteres.")

    if not validar_domicilio(data['domicilio']):
        raise ValueError("El domicilio es obligatorio y no debe superar los 255 caracteres.")

    if not validar_localidad(data['localidad']):
        raise ValueError("La localidad es obligatoria y no debe superar los 120 caracteres.")
    
    if not validar_nombre(data['nombre_contacto_emergencia']):
        raise ValueError("El nombre de contacto de emergencia es obligatorio y no debe superar los 120 caracteres.")
    
    if not validar_profesion(data['profesion']):
        raise ValueError("La profesión no es válida.")
    
    if not validar_puesto_laboral(data['puesto_laboral']):
        raise ValueError("El puesto laboral no es válido.")
    
    if not validar_numero_telefono(data['telefono']) and not validar_numero_telefono(data['telefono_contacto_emergencia']):
        raise ValueError("El número de teléfono no es válido.")

    if not validar_condicion(data['condicion']):
        raise ValueError("La condición no es válida.")
    
    try: 
        validar_fecha(data['fecha_inicio'])
    except ValueError as e:
        raise ValueError(str(e))
    
    if data['fecha_cese'] is not None:
        try:
            validar_fecha(data['fecha_cese'])
        except ValueError as e:
            raise ValueError(str(e))

    if not validar_fechas_inicio_cese(data['fecha_inicio'], data['fecha_cese']):
        raise ValueError("La fecha de inicio debe ser menor a la fecha de cese.")

    if not validar_obra_social(data['obra_social']):
        raise ValueError("La obra social no es válida.")

    if not validar_numero_afiliado(data['nro_afiliado']):
        raise ValueError("El número de afiliado no es válido.")


def validar_editar_miembro(miembro, request):
    """
    Validaciones para la edición de un miembro.
    """

    if request.form['dni'] != miembro.dni and not verificar_dni(request.form['dni']):
        raise ValueError("El DNI ya está registrado.")
    
    if not validar_dni(request.form['dni']):
        raise ValueError("El DNI no tiene un formato válido (8 dígitos).")

    if not validar_formato_email(request.form['email']):
        raise ValueError("El email no tiene un formato válido.")

    if request.form['email'] != miembro.email and not validar_email(request.form['email']):
        raise ValueError("El email ya está registrado.")

    if not validar_nombre(request.form['nombre']) or not validar_nombre(request.form['nombre_contacto_emergencia']):
        raise ValueError("El nombre es obligatorio y no debe superar los 120 caracteres.")

    if not validar_apellido(request.form['apellido']):
        raise ValueError("El apellido es obligatorio y no debe superar los 120 caracteres.")

    if not validar_numero_telefono(request.form['telefono']) and not validar_numero_telefono(request.form['telefono_contacto_emergencia']):
        raise ValueError("El número de teléfono no tiene un formato válido.")

    if not validar_profesion(request.form['profesion']):
        raise ValueError("La profesión no es válida.")
    
    if not validar_puesto_laboral(request.form['puesto_laboral']):
        raise ValueError("El puesto laboral no es válido.")
    
    if not validar_condicion(request.form['condicion']):
        raise ValueError("La condición no es válida.")
    
    try: 
        validar_fecha(request.form['fecha_inicio'])
    except ValueError as e:
        raise ValueError(str(e))
    
    if request.form['fecha_cese']:
        try:
            validar_fecha(request.form['fecha_cese'])
        except ValueError as e:
            raise ValueError(str(e))
    
    if not validar_fechas_inicio_cese(request.form['fecha_inicio'], corregir_fecha(request.form['fecha_cese'])):
        raise ValueError("La fecha de inicio debe ser menor a la fecha de cese.")

    if not validar_obra_social(request.form['obra_social']):
        raise ValueError("La obra social no es válida.")

    if not validar_numero_afiliado(request.form['nro_afiliado']):
        raise ValueError("El número de afiliado no es válido.")
    

def validar_des_asociar_miembro_a_usuario(miembro):
    """
    Valida que el miembro esté asociado a un usuario para poder des-asociarlo.
    """
    if not miembro:
        raise ValueError(f"Miembro no encontrado.")
    
    if not miembro.usuario_id:
        raise ValueError(f"El miembro con email {miembro.email} no está asociado a un usuario.")



def validar_asociar_miembro_a_usuario(miembro, usuario):
    """
    Valida que el miembro no esté asociado a un usuario para poder asociarlo
    y que el usuario no tenga un miembro asociado.
    """
    if not miembro:
        raise ValueError(f"Miembro no encontrado.")
    
    if miembro.usuario_id:
        raise ValueError(f"El miembro solicitado ya se encuentra asociado a un usuario.")
    
    if not usuario: 
        raise ValueError(f"Usuario no encontrado")
    
    miembro_asociado = equipo.obtener_miembro_asociado_usuario(usuario)

    if miembro_asociado:
        raise ValueError(f"El usuario {usuario.email} ya tiene un miembro asociado.")


def validar_busqueda_dni(term):
    """
    Valida que la búsqueda por DNI sea válida.
    """
    return term.isdigit()


def validar_busqueda_miembros(data):
    """
    Valida que los parámetros de búsqueda de miembros sea válida.
    """

    if data.get('tipo') is not None and not data.get('tipo') in ['nombre', 'apellido', 'dni', 'email']:
        raise ValueError('El tipo de búsqueda no es válido.') 

    if data.get('tipo') == 'apellido' and len(data.get('term')) > 120:
        raise ValueError('El término a buscar supera la cantidad de caracteres esperado.')

    if data.get('tipo') == 'nombre' and len(data.get('term')) > 120:
        raise ValueError('El término a buscar supera la cantidad de caracteres esperado.')
    
    if data.get('tipo')  == 'dni' and not validar_busqueda_dni(data.get('term')): 
        raise ValueError('Para la búsqueda por DNI es necesario que sólo se ingresen dígitos.')
    
    if data.get('puesto_laboral') and not validar_puesto_laboral(data.get('puesto_laboral')):
        raise ValueError(f'Puesto laboral {data.get('puesto_laboral')} no válido')
    
    if data.get('orden') is not None and not data.get('orden') in ['nombre', 'apellido', 'fecha_creacion']:
        raise ValueError('El orden de búsqueda no es válido.')
    
    if data.get('ordenacion') is not None and not data.get('ordenacion') in ['asc', 'desc']:
        raise ValueError('La ordenación no es válida.')
    
    if data.get('estado') is not None and not data.get('estado') in ['activo', 'inactivo', 'ambos']:
        raise ValueError('El estado no es válido.')