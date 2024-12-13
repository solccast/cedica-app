from src.core.users.services.services import obtener_usuario_id, obtener_rol, obtener_usuario_email, obtener_usuario_email_repetido
from re import match
from sqlalchemy.orm.exc import NoResultFound

def validar_formato_email(data):
    """Verificación que el email tenga el formato correcto y no supere la longitud máxima."""

    if not match(r"^[a-z0-9\.-]+@[a-z0-9\.-]+\.[a-z]{2,15}$", data['email'].lower()):
        raise ValueError("El formato del email es inválido.")
    if len(data['email']) > 120:
        raise ValueError("El email no puede superar los 120 caracteres.")


def validar_alias(data):
    """Verificación que el alias no esté vacío y no supere la longitud máxima."""

    if not data['alias']:
        raise ValueError("El campo 'alias' no puede estar vacío.")
    if len(data['alias']) > 120:
        raise ValueError("El alias no puede superar los 120 caracteres.")
    

def validar_bloqueado(data):
    """Verificación que el campo bloqueado no esté vacío y sea de tipo booleano."""

    if not data['bloqueado']:
        raise ValueError("El campo 'bloqueado' no puede estar vacío.")
    if data['bloqueado'].lower() not in ['true', 'false']:
        raise ValueError("El campo 'bloqueado' debe ser 'Sí' o 'No'.")
    data['bloqueado'] = data['bloqueado'] == 'true'


def validar_rol(data):
    """Verificación que el id del rol sea uno de los disponibles y conversión del campo rol a un número entero."""

    try:
        data['rol_id'] = int(data['rol_id'])
    except ValueError:
        raise ValueError("El rol debe ser un número válido.")
    try:
        obtener_rol(data['rol_id'])
    except NoResultFound:
        raise ValueError("El rol proporcionado no existe.")


def validar_estado(estado):
    """Valida el estado de los filtros de usuarios."""

    """Conversión del parámetro a minúsculas."""
    estado = estado.lower()
    if estado not in ['si', 'no']:
        raise ValueError("El valor de estado debe ser 'bloqueado' o 'no bloqueado'")


def validar_crear_usuario(data):
    """Validación de los datos ingresados para crear un usuario."""
    
    """Verificación que el email no esté vacío y sea único."""
    if not data['email']:
        raise ValueError("El campo 'email' no puede estar vacío.")
    if obtener_usuario_email(data['email']):
        raise ValueError("El email ya está registrado.")
    
    """Verificación que la contraseña no esté vacía, tenga al menos 5 caracteres y menos de 64 caracteres."""
    if not data['password']:
        raise ValueError("El campo 'contraseña' no puede estar vacío.")
    if len(data['password']) < 5:
        raise ValueError("La contraseña debe tener al menos 5 caracteres.")
    if len(data['password']) > 64:
        raise ValueError("La contraseña no debe superar los 64 caracteres.")

    validar_formato_email(data)
    validar_alias(data)
    validar_bloqueado(data)
    validar_rol(data)
    

def validar_actualizar_usuario(user_id, data):
    """Validación de los datos ingresados para actualizar un usuario."""

    """Verificación que el email sea único, excluyendo el usuario actual."""
    if not data['email']:
        raise ValueError("El campo 'email' no puede estar vacío.")
    if obtener_usuario_email_repetido(data['email'], user_id):
        raise ValueError("El email ya está registrado.")
    
    """Verificación que la contraseña, si se proporciona, tenga al menos 5 caracteres y menos de 64 caracteres."""
    if 'password' in data and len(data['password']) < 5:
        raise ValueError("La contraseña debe tener al menos 5 caracteres.")
    if 'password' in data and len(data['password']) > 64:
        raise ValueError("La contraseña no debe superar los 64 caracteres.")

    validar_formato_email(data)
    validar_alias(data)
    validar_bloqueado(data)
    validar_rol(data)


def generar_alias(data):
    """Generación del alias a partir del email del usuario."""

    data['alias'] = data['email'].split('@')[0]
    data['alias'] = data['alias'][:120]


def validar_bloquear_desbloquear_usuario(usuario, data):
    """Validación de los datos ingresados para bloquear/desbloquear un usuario, verificando que el usuario no sea system admin."""

    """Verificación que el usuario no sea system admin."""
    if(usuario.rol.is_admin):
        raise Exception("El usuario a bloquear/desbloquear no puede ser system admin.")
    validar_bloqueado(data)


def validar_registrar_usuario_google(data):
    """Validación de los datos ingresados para registrar un usuario con Google."""

    validar_formato_email(data)
    generar_alias(data)


def validar_filtros_usuarios(data):
    """Valida los filtros recibidos para buscar los usuarios."""

    if 'bloqueado' in data and data['bloqueado']:
        validar_estado(data['bloqueado'])
    if 'rol_id' in data and data['rol_id']:
        validar_rol(data.to_dict())


def validar_id_usuario(user_id):
    """Valida que un usuario exista a partir de su ID."""

    usuario = obtener_usuario_id(user_id)
    
    if usuario is None:
        raise ValueError(f"El usuario seleccionado no existe.")
    return usuario