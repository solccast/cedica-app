from datetime import datetime
from src.core.database import db
from src.core.users.models.usuario import Usuario
from src.core.users.models.rol import Rol
from src.core.users.models.permiso import Permiso
from src.core.cobros.models.cobro import Cobro
from src.core.bcrypt import bcrypt

def cargar_datos_iniciales():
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

    permiso_cobro_index = Permiso(nombre="cobro_index")
    permiso_cobro_new = Permiso(nombre="cobro_new")
    permiso_cobro_destroy = Permiso(nombre="cobro_destroy")
    permiso_cobro_update = Permiso(nombre="cobro_update")
    permiso_cobro_show = Permiso(nombre="cobro_show")

    # Agregar permisos a la sesión
    db.session.add(permiso_user_index)
    db.session.add(permiso_user_new)
    db.session.add(permiso_user_destroy)
    db.session.add(permiso_user_update)
    db.session.add(permiso_user_show)

    db.session.add(permiso_cobro_index)
    db.session.add(permiso_cobro_new)
    db.session.add(permiso_cobro_destroy)
    db.session.add(permiso_cobro_update)
    db.session.add(permiso_cobro_show)

    # Asignar permisos específicos a cada rol
    rol_tecnica.permisos.extend([
        permiso_user_index,
        permiso_user_new,
        permiso_user_update,
        permiso_user_show,
        permiso_cobro_index,
        permiso_cobro_new,
        permiso_cobro_destroy,
        permiso_cobro_update,
        permiso_cobro_show
    ])

    rol_ecuestre.permisos.extend([
        permiso_user_index,
        permiso_user_new,
        permiso_user_update,
        permiso_user_show,
        permiso_user_destroy
    ])

    rol_voluntariado.permisos.extend([
        permiso_user_index,
        permiso_user_new,
        permiso_user_show,
    ])

    rol_administracion.permisos.extend([
        permiso_user_index,
        permiso_user_new,
        permiso_user_update,
        permiso_user_destroy,
        permiso_user_show,
    ])

    # Crear 10 usuarios dinámicamente con el rol de "Ecuestre"
    usuarios_creados = []
    for i in range(1, 10):
        usuario_ecuestre = Usuario(
            email=f"{i}@example.com",
            alias=f"Ecuestre{i}",
            password=bcrypt.generate_password_hash(f"contraseña{i}").decode('utf-8'),
            activo=True,
            bloqueado=False,
            system_admin=True,
            rol=rol_tecnica if i % 2 == 1 else rol_administracion,
        )
        db.session.add(usuario_ecuestre)
        usuarios_creados.append(usuario_ecuestre)

    # Confirmar la creación de los usuarios antes de asociarlos con cobros
    db.session.commit()

    # Crear algunos cobros para los usuarios creados
    for i, usuario in enumerate(usuarios_creados, start=1):
        cobro = Cobro(
            fecha_pago=datetime.now(),
            medio_pago="EFECTIVO" if i % 2 == 0 else "TARJETA_CREDITO",
            monto=1000 * i,
            observaciones=f"Cobro número {i}",
            recibido_por_id=1 if i % 2 == 0 else 2,
            amazona_id=1 if i % 2 == 0 else 2
        )
        db.session.add(cobro)

    # Confirmar los cambios en la base de datos
    db.session.commit()
    print("Datos iniciales cargados exitosamente, incluyendo cobros.")