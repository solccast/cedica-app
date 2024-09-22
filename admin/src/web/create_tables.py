from src.core.database import db
from src.core.users.models.usuario import Usuario
from src.core.users.models.rol import Rol
from src.core.users.models.permiso import Permiso
from werkzeug.security import generate_password_hash

def crear_datos_iniciales():
    # Crear permisos
    permiso_index = Permiso(nombre='user_index')
    permiso_new = Permiso(nombre='user_new')
    permiso_destroy = Permiso(nombre='user_destroy')
    permiso_update = Permiso(nombre='user_update')
    permiso_show = Permiso(nombre='user_show')

    # Agregar permisos a la sesión
    db.session.add_all([permiso_index, permiso_new, permiso_destroy, permiso_update, permiso_show])
    db.session.commit()

    # Crear roles
    rol_system_admin = Rol(nombre='System Admin')
    rol_tecnica = Rol(nombre='Técnica')
    rol_ecuestre = Rol(nombre='Ecuestre')
    rol_voluntariado = Rol(nombre='Voluntariado')
    rol_administracion = Rol(nombre='Administración')

    # Agregar roles a la sesión
    db.session.add_all([rol_system_admin, rol_tecnica, rol_ecuestre, rol_voluntariado, rol_administracion])
    db.session.commit()

    # Asignar permisos a roles
    rol_system_admin.permisos.extend([permiso_index, permiso_new, permiso_destroy, permiso_update, permiso_show])
    rol_tecnica.permisos.extend([permiso_index, permiso_show, permiso_update])
    rol_ecuestre.permisos.extend([permiso_index, permiso_show])
    rol_voluntariado.permisos.extend([permiso_index, permiso_show])
    rol_administracion.permisos.extend([permiso_index, permiso_show, permiso_update])

    # Agregar los roles actualizados a la sesión
    db.session.commit()

    # Crear usuarios
    user_admin = Usuario(
        email='admin@example.com',
        alias='Admin',
        password=generate_password_hash('adminpassword'),
        activo=True,
        rol_id=rol_system_admin.id
    )

    user_tecnica = Usuario(
        email='tecnica@example.com',
        alias='Técnica',
        password=generate_password_hash('tecnicapassword'),
        activo=True,
        rol_id=rol_tecnica.id
    )

    # Agregar usuarios a la sesión
    db.session.add_all([user_admin, user_tecnica])
    db.session.commit()

    print("Roles, permisos y usuarios creados exitosamente.")

if __name__ == "__main__":
    crear_datos_iniciales()