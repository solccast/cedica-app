from src.core.users.models.usuario import Usuario
from src.core.users.services.services import obtener_usuario_id
from re import match

def validar_formato_email(data):
    """Verificación que el email tenga el formato correcto."""
    if not match(r"^[a-z0-9\.-]+@[a-z0-9\.-]+\.[a-z]{2,15}$", data['email'].lower()):
        raise ValueError("El formato del email es inválido.")


def validar_alias(data):
    """Verificación que el alias no esté vacío."""

    if not data['alias']:
        raise ValueError("El campo 'alias' no puede estar vacío.")
    

def validar_bloqueado(data):
    """Verificación que el campo bloqueado no esté vacío y sea de tipo booleano."""

    if not data['bloqueado']:
        raise ValueError("El campo 'bloqueado' no puede estar vacío.")
    if data['bloqueado'].lower() not in ['true', 'false']:
        raise ValueError("El campo 'bloqueado' debe ser 'Sí' o 'No'.")
    data['bloqueado'] = data['bloqueado'] == 'true'


def validar_rol(data):
    """Verificación y conversión del campo rol a un número entero."""

    try:
        data['rol_id'] = int(data['rol_id'])
    except ValueError:
        raise ValueError("El rol debe ser un número válido.")
    
    """Verificación que el id del rol sea uno de los cuatro disponibles."""
    roles_permitidos = [1, 2, 3, 4]
    if data['rol_id'] not in roles_permitidos:
        raise ValueError("El rol proporcionado no es válido.")


def validar_crear_usuario(data):
    """Validación de los datos ingresados para crear un usuario."""
    
    """Verificación que el email no esté vacío y sea único."""
    if not data['email']:
        raise ValueError("El campo 'email' no puede estar vacío.")
    if Usuario.query.filter_by(email=data['email']).first():
        raise ValueError("El email ya está registrado.")
    
    """Verificación que la contraseña no esté vacía y tenga al menos 5 caracteres."""
    if not data['password']:
        raise ValueError("El campo 'contraseña' no puede estar vacío.")
    if len(data['password']) < 5:
        raise ValueError("La contraseña debe tener al menos 5 caracteres.")

    validar_formato_email(data)
    validar_alias(data)
    validar_bloqueado(data)
    validar_rol(data)
    

def validar_actualizar_usuario(user_id, data):
    """Validación de los datos ingresados para actualizar un usuario."""

    """Verificación que el email sea único, excluyendo el usuario actual."""
    if not data['email']:
        raise ValueError("El campo 'email' no puede estar vacío.")
    if Usuario.query.filter(Usuario.email == data['email'], Usuario.id != user_id).first():
        raise ValueError("El email ya está registrado.")
    
    """Verificación que la contraseña, si se proporciona, tenga al menos 5 caracteres."""
    if 'password' in data and len(data['password']) < 5:
        raise ValueError("La contraseña debe tener al menos 5 caracteres.")

    validar_formato_email(data)
    validar_alias(data)
    validar_bloqueado(data)
    validar_rol(data)


def validar_bloquear_desbloquear_usuario(user_id, data):
    """Validación de los datos ingresados para bloquear/desbloquear un usuario, verificando que el usuario no sea system admin."""

    """Verificación que el usuario no sea system admin."""
    usuario = obtener_usuario_id(user_id)
    if(usuario.rol.nombre == 'System Admin'):
        raise Exception("El usuario a bloquear/desbloquear no puede ser system admin.")
    validar_bloqueado(data)


def validar_registrar_usuario_google(data):
    """Validación de los datos ingresados para registrar un usuario con Google."""

    validar_formato_email(data)
    