from src.core.database import db
from src.core.users.models.usuario import Usuario

"""Validación de los datos ingresados para crear un usuario."""
def validar_crear_usuario(data):
    
    """Verificación que el email sea único."""
    if Usuario.query.filter_by(email=data['email']).first():
        raise ValueError("El email ya está registrado.")
    
    """Verificación que los campos email, alias, password, activo, rol_id no sean vacíos en caso de que se reciban."""
    for campo in ['email', 'alias', 'password', 'rol_id']:
        if not data[campo]:
            raise ValueError(f"El campo {campo} no puede estar vacío.")
    
    """Verificación que el campo activo sea de tipo boolean."""
    if not isinstance(data['activo'], bool):
        raise ValueError("El campo 'activo' debe ser verdadero o falso.")
    
    """Verificación que el id del rol sea uno de los cuatro disponibles."""
    roles_permitidos = [1, 2, 3, 4]
    if data.get('rol_id') not in roles_permitidos:
        raise ValueError("El rol proporcionado no es válido.")


"""Validación de los datos ingresados para actualizar un usuario."""
def validar_actualizar_usuario(user_id, data):
    
    """Verificación que el email sea único, excluyendo el usuario actual."""
    if 'email' in data:
        if Usuario.query.filter(Usuario.email == data['email'], Usuario.id != user_id).first():
            raise ValueError("El email ya está registrado.")
    
    """Verificación que los campos email, alias, password, activo, rol_id no sean vacíos en caso de que se reciban."""
    for campo in ['email', 'alias', 'password', 'rol_id']:
        if campo in data and not data[campo]:
            raise ValueError(f"El campo {campo} no puede estar vacío.")
    
    """Verificación que el campo activo sea de tipo boolean."""
    if 'activo' in data and not isinstance(data['activo'], bool):
        raise ValueError("El campo 'activo' debe ser verdadero o falso.")
    
    """Verificación que el id del rol sea uno de los cuatro disponibles."""
    roles_permitidos = [1, 2, 3, 4]
    if data.get('rol_id') not in roles_permitidos:
        raise ValueError("El rol proporcionado no es válido.")
    

"""Validación de los datos ingresados para gestionar el rol de un usuario."""
def validar_gestionar_rol_usuario(data):

    """Verificación que los campos rol_id y asignar no sean vacíos."""
    if 'rol_id' not in data or 'asignar' not in data:
        raise ValueError("Los campos 'rol_id' y 'asignar' son obligatorios.")


"""Validación de los datos ingresados para activar/bloquear a un usuario."""
def validar_activar_bloquear_usuario(data):

    """Verificación que el campo bloqueado esté en la petición."""
    if 'bloqueado' not in data:
        raise ValueError("El campo 'bloqueado' es obligatorio.")