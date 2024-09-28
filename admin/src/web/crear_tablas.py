from datetime import datetime
from src.core.database import db
from src.core.users.models.usuario import Usuario
from src.core.users.models.rol import Rol
from src.core.users.models.permiso import Permiso

def cargar_datos_iniciales():
    # Asegúrate de que la base de datos esté limpia antes de cargar datos
    db.drop_all()
    db.create_all()

    # Crear roles
    rol_tecnica = Rol(nombre="Técnica")
    rol_ecuestre = Rol(nombre="Ecuestre")
    rol_voluntariado = Rol(nombre="Voluntariado")
    rol_administracion = Rol(nombre="Administración")

    # Agregar roles a la sesión
    db.session.add(rol_tecnica)
    db.session.add(rol_ecuestre)
    db.session.add(rol_voluntariado)
    db.session.add(rol_administracion)

    # Crear permisos
    permiso_user_index = Permiso(nombre="user_index")
    permiso_user_new = Permiso(nombre="user_new")
    permiso_user_destroy = Permiso(nombre="user_destroy")
    permiso_user_update = Permiso(nombre="user_update")
    permiso_user_show = Permiso(nombre="user_show")

    # Agregar permisos a la sesión
    db.session.add(permiso_user_index)
    db.session.add(permiso_user_new)
    db.session.add(permiso_user_destroy)
    db.session.add(permiso_user_update)
    db.session.add(permiso_user_show)

    # Crear un administrador
    admin = Usuario(
        email="admin@example.com",
        alias="Admin",
        password="admin_password",
        activo=True,
        bloqueado=False,
        system_admin=True,
        rol=rol_administracion
    )
    db.session.add(admin)

    # Crear un usuario para el rol técnica
    usuario_tecnica = Usuario(
        email="tecnica@example.com",
        alias="Técnica",
        password="tecnica_password",
        activo=True,
        bloqueado=False,
        system_admin=False,
        rol=rol_tecnica
    )
    db.session.add(usuario_tecnica)

    # Crear 100 usuarios dinámicamente con el rol de "Ecuestre"
    for i in range(1, 101):
        usuario_ecuestre = Usuario(
            email=f"ecuestre{i}@example.com",
            alias=f"Ecuestre{i}",
            password=f"ecuestre_password{i}",
            activo=True,
            bloqueado=False,
            system_admin=False,
            rol=rol_ecuestre
        )
        db.session.add(usuario_ecuestre)

    # Confirmar los cambios en la base de datos
    db.session.commit()
    print("Datos iniciales cargados exitosamente.")