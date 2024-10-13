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

    #ADMINISTRACIÓN - Permisos módulo 4 - Equipo
    permiso_miembro_index = Permiso(nombre="miembro_index") #Permiso para acceder al listado de miembros
    permiso_miembro_show = Permiso(nombre="miembro_show") #Permiso para ver el detalle de un miembro
    permiso_miembro_new = Permiso(nombre="miembro_new") #Permiso para acceder al formulario de un nuevo miembro
    permiso_miembro_create = Permiso(nombre="miembro_create") #Permiso para crear un nuevo miembro
    permiso_miembro_edit = Permiso(nombre="miembro_edit") #Permiso para acceder al formulario de edición de un miembro
    permiso_miembro_update = Permiso(nombre="miembro_update") #Permiso para actualizar un miembro
    permiso_miembro_destroy = Permiso(nombre="miembro_destroy") #Permiso para eliminar un miembro
    permiso_miembro_assign_user = Permiso(nombre="miembro_assign_user") #Permiso para asignar un usuario a un miembro
    permiso_miembro_desassign_user = Permiso(nombre="miembro_desassign_user") #Permiso para desasignar un usuario a un miembro
    
    db.session.add(permiso_miembro_index)
    db.session.add(permiso_miembro_show)
    db.session.add(permiso_miembro_new)
    db.session.add(permiso_miembro_create)
    db.session.add(permiso_miembro_edit)
    db.session.add(permiso_miembro_update)
    db.session.add(permiso_miembro_destroy)
    db.session.add(permiso_miembro_assign_user)
    db.session.add(permiso_miembro_desassign_user)

    #Permisos módulo 5 - Pagos
    permiso_pagos_index = Permiso(nombre="pagos_index") #Permiso para acceder al listado de pagos
    permiso_pagos_show = Permiso(nombre="pagos_show") #Permiso para ver el detalle de un pago
    permiso_pagos_update = Permiso(nombre="pagos_update") #Permiso para actualizar un pago
    permiso_pagos_create = Permiso(nombre="pagos_create") #Permiso para crear un pago
    permiso_pagos_destroy = Permiso(nombre="pagos_destroy") #Permiso para eliminar un pago
    
    db.session.add(permiso_pagos_index)
    db.session.add(permiso_pagos_show)
    db.session.add(permiso_pagos_update)
    db.session.add(permiso_pagos_create)
    db.session.add(permiso_pagos_destroy)

    #Permisos modulo 6 - J&A
    permiso_ja_index = Permiso(nombre="ja_index") #Permiso para acceder al listado de J&A
    permiso_ja_show = Permiso(nombre="ja_show") #Permiso para ver el detalle de un J&A	
    permiso_ja_update = Permiso(nombre="ja_update") #Permiso para actualizar un J&A
    permiso_ja_new = Permiso(nombre="ja_new") #Permiso para acceder al formulario de un nuevo J&A
    permiso_ja_create = Permiso(nombre="ja_create") #Permiso para crear un nuevo J&A
    permiso_ja_destroy = Permiso(nombre="ja_destroy") #Permiso para eliminar un J&A

    db.session.add(permiso_ja_index)
    db.session.add(permiso_ja_show)
    db.session.add(permiso_ja_update)
    db.session.add(permiso_ja_new)
    db.session.add(permiso_ja_create)
    db.session.add(permiso_ja_destroy)

    #Permisos modulo 7 - Cobros
    permiso_cobros_index = Permiso(nombre="cobros_index") #Permiso para acceder al listado de cobros
    permiso_cobros_show = Permiso(nombre="cobros_show") #Permiso para ver el detalle de un cobro
    permiso_cobros_new = Permiso(nombre="cobros_new") #Permiso para acceder al formulario de un nuevo cobro
    permiso_cobros_create = Permiso(nombre="cobros_create") #Permiso para crear un nuevo cobro
    permiso_cobros_update = Permiso(nombre="cobros_update") #Permiso para actualizar un cobro
    permiso_cobros_destroy = Permiso(nombre="cobros_destroy") #Permiso para eliminar un cobro

    db.session.add(permiso_cobros_index)
    db.session.add(permiso_cobros_show)
    db.session.add(permiso_cobros_new)
    db.session.add(permiso_cobros_create)
    db.session.add(permiso_cobros_update)
    db.session.add(permiso_cobros_destroy)

    #Permisos modulo 8 - Ecuestre
    permiso_ecuestre_index = Permiso(nombre="ecuestre_index") #Permiso para acceder al listado de ecuestres
    permiso_ecuestre_show = Permiso(nombre="ecuestre_show") #Permiso para ver el detalle de un ecuestre
    permiso_ecuestre_update = Permiso(nombre="ecuestre_update") #Permiso para actualizar un ecuestre
    permiso_ecuestre_new = Permiso(nombre="ecuestre_new") #Permiso para acceder al formulario de un nuevo ecuestre
    permiso_ecuestre_create = Permiso(nombre="ecuestre_create") #Permiso para crear un nuevo ecuestre
    permiso_ecuestre_destroy = Permiso(nombre="ecuestre_destroy") #Permiso para eliminar un ecuestre

    db.session.add(permiso_ecuestre_index)
    db.session.add(permiso_ecuestre_show)
    db.session.add(permiso_ecuestre_update)
    db.session.add(permiso_ecuestre_new)
    db.session.add(permiso_ecuestre_create)
    db.session.add(permiso_ecuestre_destroy)

    rol_administracion.permisos.extend([
        permiso_user_index,
        #permiso_user_new , No puedo crear un nuevo usuario 
        #permiso_user_update, no puedo actualizar un usuario
        #permiso_user_destroy, no puedo eliminar un usuario
        permiso_user_show, #Lo dejo para que pueda ver el perfil de los usuarios, así asocia los datos, 
        permiso_miembro_assign_user,
        permiso_miembro_desassign_user,
        permiso_miembro_create,
        permiso_miembro_destroy,
        permiso_miembro_index,
        permiso_miembro_new,
        permiso_miembro_show,
        permiso_miembro_edit,
        permiso_miembro_update,
        permiso_pagos_index,
        permiso_pagos_show,
        permiso_pagos_update,
        permiso_pagos_create,
        permiso_pagos_destroy,
        permiso_ja_index,
        permiso_ja_create,
        permiso_ja_destroy,
        permiso_ja_new,
        permiso_ja_show,
        permiso_ja_update,
        permiso_cobros_index,
        permiso_cobros_show,
        permiso_cobros_create,
        permiso_cobros_destroy,
        permiso_cobros_new,
        permiso_cobros_update,
        permiso_ecuestre_index,
        permiso_ecuestre_show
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