from src.core.users.models.usuario import Usuario

def validar_crear_usuario(data):
    """Validación de los datos ingresados para crear un usuario."""
    
    """Verificación que los campos email, alias, password, rol_id no sean vacíos en caso de que se reciban."""
    for campo in ['email', 'alias', 'password', 'rol_id']:
        if not data[campo]:
            raise ValueError(f"El campo {campo} no puede estar vacío.")
        
    """Verificación que el email sea único."""
    if Usuario.query.filter_by(email=data['email']).first():
        raise ValueError("El email ya está registrado.")
    
    """Verificación que la contraseña tenga al menos 5 caracteres."""
    if len(data['password']) < 5:
        raise ValueError("La contraseña debe tener al menos 5 caracteres.")
    
    """Verificación que el campo activo sea de tipo boolean."""
    if not isinstance(data['activo'], bool):
        raise ValueError("El campo 'activo' debe ser si o no.")
    
    """Verificación que el campo bloqueado sea de tipo boolean."""
    if not isinstance(data['bloqueado'], bool):
        raise ValueError("El campo 'bloqueado' debe ser si o no.")
    
    """Verificación y conversión del campo rol a un número entero."""
    try:
        data['rol_id'] = int(data['rol_id'])
    except ValueError:
        raise ValueError("El rol debe ser un número válido.")

    """Verificación que el id del rol sea uno de los cuatro disponibles."""
    roles_permitidos = [1, 2, 3, 4]
    if data.get('rol_id') not in roles_permitidos:
        raise ValueError("El rol proporcionado no es válido.")
    

def validar_actualizar_usuario(user_id, data):
    """Validación de los datos ingresados para actualizar un usuario."""

    """Verificación que los campos email, alias, password, rol_id no sean vacíos en caso de que se reciban."""
    for campo in ['email', 'alias', 'password', 'rol_id']:
        if campo in data and not data[campo]:
            raise ValueError(f"El campo {campo} no puede estar vacío.")

    """Verificación que el email sea único, excluyendo el usuario actual."""
    if 'email' in data:
        if Usuario.query.filter(Usuario.email == data['email'], Usuario.id != user_id).first():
            raise ValueError("El email ya está registrado.")
    
    """Verificación que la contraseña, si se proporciona, tenga al menos 5 caracteres."""
    if 'password' in data and len(data['password']) < 5:
        raise ValueError("La contraseña debe tener al menos 5 caracteres.")

    """Verificación que el campo activo sea de tipo boolean."""
    if 'activo' in data and not isinstance(data['activo'], bool):
        raise ValueError("El campo 'activo' debe ser si o no.")
    
    """Verificación que el campo bloqueado sea de tipo boolean."""
    if 'bloqueado' in data and not isinstance(data['bloqueado'], bool):
        raise ValueError("El campo 'bloqueado' debe ser si o no.")
    
    """Verificación y conversión del campo rol a un número entero."""
    try:
        data['rol_id'] = int(data['rol_id'])
    except ValueError:
        raise ValueError("El rol debe ser un número válido.")

    """Verificación que el id del rol sea uno de los cuatro disponibles."""
    roles_permitidos = [1, 2, 3, 4]
    if data.get('rol_id') not in roles_permitidos:
        raise ValueError("El rol proporcionado no es válido.")
    

def validar_gestionar_rol_usuario(rol_id):
    """Validación de los datos ingresados para gestionar el rol de un usuario."""
    
    """Verificación y conversión del campo rol a un número entero."""
    try:
        rol_id = int(rol_id)
    except ValueError:
        raise ValueError("El rol debe ser un número válido.")

    """Validación de que el rol_id sea válido."""
    roles_permitidos = [1, 2, 3, 4]
    if rol_id not in roles_permitidos:
        raise ValueError("El rol proporcionado no es válido.")


def validar_activar_bloquear_usuario(data):
    """Validación de los datos ingresados para activar/bloquear a un usuario."""

    """Verificación que el campo bloqueado esté en la petición."""
    if 'bloqueado' not in data:
        raise ValueError("El campo 'bloqueado' es obligatorio.")