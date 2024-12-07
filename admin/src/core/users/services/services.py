from src.core.database import db
from src.core.users.models.usuario import Usuario
from src.core.users.models.permiso import Permiso
from src.core.users.models.rol import Rol
from src.core.equipo.miembro import Miembro
from src.core.bcrypt import bcrypt
from flask import session
from sqlalchemy import asc, desc, func
from src.core import constants


def crear_usuario(data):
    """Creación de un usuario."""

    """Hashing de la contraseña."""
    password_hash = bcrypt.generate_password_hash(data["password"]).decode('utf-8')

    """Creación del usuario."""
    usuario = Usuario(
        email=data['email'],
        alias=data['alias'],
        password=password_hash,
        bloqueado=data['bloqueado'],
        rol_id=data['rol_id']
    )

    """Almacenamiento del usuario en la BD."""
    db.session.add(usuario)
    db.session.commit()


def obtener_usuarios(query_params):
    """Obtener usuarios con búsqueda, ordenamiento y paginación."""

    """Obtención de todos los usuarios exceptuando el que tiene la sesión actual."""
    query = Usuario.query
    id = session.get('user')
    if id:
        query = query.filter(Usuario.id != id)

    """ Se restringe la búsqueda a los usuarios aprobados. """
    if not 'aprobado' in query_params:
        query = query.filter_by(aprobado=True)
    else: 
        query = query.filter_by(aprobado=False)

    """Búsqueda opcional de los usuarios por email, chequeando que no esté vacío."""
    if 'email' in query_params and query_params['email']:
        """
        El operador ilike busca cadenas de carácteres de forma insensible a las mayúsculas y minúsculas,
        mientras que el uso del signo % permite que la cadena de carácteres dada por el usuario pueda estar contenida
        dentro del email y no que deba coincidir estrictamente.
        """
        query = query.filter(Usuario.email.ilike(f"%{query_params['email']}%"))
    
    """Búsqueda opcional de los usuarios por campo bloqueado."""
    if 'bloqueado' in query_params:

        """Conversión del parámetro a minúsculas."""
        campo_bloqueado = query_params['bloqueado'].lower()

        """Búsqueda de usuarios bloqueados."""
        if campo_bloqueado == 'si':
            query = query.filter_by(bloqueado=True)

        """Búsqueda de usuarios no bloqueados."""
        if campo_bloqueado == 'no':
            query = query.filter_by(bloqueado=False)
    
    """Búsqueda opcional de los usuarios por rol, chequeando que no esté vacío."""
    if 'rol_id' in query_params and query_params['rol_id']:
        query = query.filter_by(rol_id=query_params['rol_id'])
    
    """
    Ordenamiento de los usuarios, sort_by indica la condición de ordenamiento que puede ser
    el email o la fecha de creación, y order indica si es de forma ascendente o descendente.
    """
    if query_params.get('sort_by') and query_params.get('order'):
        if query_params['sort_by'] == 'email':
            query = query.order_by(asc(Usuario.email) if query_params['order'] == 'asc' else desc(Usuario.email))
        elif query_params['sort_by'] == 'created_at':
            query = query.order_by(asc(Usuario.created_at) if query_params['order'] == 'asc' else desc(Usuario.created_at))
    else:
        """Ordenamiento por defecto por alias si no se especifica otro."""
        query = query.order_by(asc(Usuario.alias))

    """
    Obtención del número de página actual, en caso de no haber definido uno se pone por defecto la página 1.
    Además se convierte a entero.
    """
    pagina = int(query_params.get('page', 1))

    """
    Paginación de la respuesta, error_out=false indica que si no existe
    la página mencionada no se debe generar un error sino retornar una lista vacía.
    """
    usuarios_paginados = query.paginate(page=pagina, per_page=constants.PER_PAGE, error_out=False)

    """Retorno de los usuarios paginados."""
    return usuarios_paginados


def actualizar_usuario(usuario, data):
    """Actualización de un usuario."""
    
    """Actualización del usuario con los datos provistos."""
    if usuario:
        if 'email' in data:
            usuario.email = data['email']
        if 'alias' in data:
            usuario.alias = data['alias']
        if 'password' in data:
            usuario.password = bcrypt.generate_password_hash(data["password"]).decode('utf-8')
        if 'rol_id' in data:
            usuario.rol_id = data['rol_id']
        if 'bloqueado' in data:
            usuario.bloqueado = data['bloqueado']
        if 'aprobado' in data: 
            usuario.aprobado = data['aprobado']

        
        """Almacenamiento del usuario en la BD."""
        db.session.commit()


def eliminar_usuario(user_id):
    """Eliminación de un usuario."""

    """Se obtiene el usuario."""
    usuario = Usuario.query.get(user_id)
    
    """Eliminación del usuario en la BD."""
    if usuario:
        db.session.delete(usuario)
        db.session.commit()


def activar_bloquear_usuario(user_id, bloqueado):
    """Activación/bloqueo de un usuario."""

    """Obtención del usuario."""
    usuario = Usuario.query.get(user_id)
    
    """Actualización del estado bloqueado del usuario."""
    if usuario:
        usuario.bloqueado = bloqueado
        db.session.commit()


def gestionar_rol_usuario(user_id, rol_id):
    """Asignación/desasignación del rol a un usuario."""
    
    """Se obtiene el usuario."""
    usuario = Usuario.query.get(user_id)
    
    """Actualización del rol del usuario."""
    if usuario:
        usuario.rol_id = rol_id
        db.session.commit()


def obtener_roles():
    """Obtención de todos los roles."""
    return Rol.query.all()


def obtener_usuario_id(user_id):
    """Obtener usuario a partir de su id."""
    return Usuario.query.get(user_id)


def obtener_usuario_email(email):
    """Encontrar usuario a partir de su email."""
    return Usuario.query.filter_by(email=email).first()


def validar_contraseña(user, password):
    """Validación de la contraseña de un usuario."""
    
    if user.password and bcrypt.check_password_hash(user.password, password):
        return user
    else:
        return None
    

def obtener_usuarios_sin_miembro():
    """Obtener los usuarios que no tienen un miembro asociado."""
    usuarios_sin_miembro = Usuario.query.outerjoin(Miembro, Usuario.id == Miembro.usuario_id).filter(Miembro.usuario_id.is_(None)).all()
    return usuarios_sin_miembro


def es_system_admin(id):
    """Retorna un booleano indicando si el usuario tiene el rol system_admin."""
    print('Entramos a la función es_system_admin: ', id)
    usuario = obtener_usuario_id(id)
    if usuario:
        return usuario.rol.is_admin
    else:
        return False
    

def usuario_esta_bloqueado(usuario):
    """
    Retorna un booleano indicando si el usuario está bloqueado. 
    """
    if usuario:
        return usuario.bloqueado
    

def usuario_aprobado(usuario):
    """
    Retorna un booleano indicando si el usuario está aprobado.
    """
    if usuario:
        return usuario.aprobado    


def obtener_usuarios_pendientes():
    """
    Retorna los usuarios que están pendientes de aprobación.
    """
    usuarios_pendientes = Usuario.query.filter_by(aprobado=True).all()
    return usuarios_pendientes


def registrar_usuario_google(user):
    """
    Registra un usuario en la base de datos con los datos de Google.
    """
    usuario = Usuario(
        email=user["email"],
        alias=user["alias"],
        password=None,
        bloqueado=True,
        rol_id=None,
        aprobado=False
    )
    
    db.session.add(usuario)
    db.session.commit()


def obtener_rol(rol_id):
    """Retorna el rol dado su ID."""
    return Rol.query.filter_by(id=rol_id).one()


def obtener_usuario_email_repetido(email, user_id):
    """Retorna el usuario con el email solicitado pero que no sea el usuario actual."""
    return Usuario.query.filter(Usuario.email == email, Usuario.id != user_id).first()


def validar_permiso(permiso):
    """Verifica si el usuario tiene el permiso solicitado."""
    usuario = obtener_usuario_id(session.get('user'))

    """Verifica si el permiso solicitado tiene como alguno de sus roles el del usuario actual."""
    if usuario:
        return db.session.query(Permiso).filter(
            Permiso.nombre == permiso,
            Permiso.roles.any(id=usuario.rol.id)
        ).scalar() is not None

    return False


# Funciones asociadas al módulo de estadísticas
def count_total_users():
    """Retorna el total de usuarios registrados."""
    return db.session.query(func.count(Usuario.id)).scalar()


def count_users_by_condition(condition):
    """Retorna el número de usuarios basado en una condición."""
    return db.session.query(func.count(Usuario.id)).filter(condition).scalar()