from src.core.database import db
from src.core.users.models.rol import Rol
from src.core.users.models.permiso import Permiso

def cargar_datos_iniciales():
    """Creación de las tablas iniciales roles y permisos."""

    # Crear roles
    rol_tecnica = Rol(nombre="Técnica")
    rol_ecuestre = Rol(nombre="Ecuestre")
    rol_voluntariado = Rol(nombre="Voluntariado")
    rol_administracion = Rol(nombre="Administración")
    rol_system_admin = Rol(nombre="System Admin", is_admin=True)
    # Agregar roles a la sesión
    db.session.add(rol_tecnica)
    db.session.add(rol_ecuestre)
    db.session.add(rol_voluntariado)
    db.session.add(rol_administracion)
    db.session.add(rol_system_admin)


    # Permisos módulo 2 - usuarios
    permiso_user_index = Permiso(nombre="user_index") #Permiso para acceder al listado de usuarios
    permiso_user_new = Permiso(nombre="user_new") #Permiso para crear un usuario.
    permiso_user_destroy = Permiso(nombre="user_destroy") #Permiso para eliminar un usuario.
    permiso_user_update = Permiso(nombre="user_update") #Permiso para actualizar un usuario.
    permiso_user_show = Permiso(nombre="user_show") #Permiso para mostrar los datos de un usuario.
    permiso_user_accept = Permiso(nombre="user_accept") #Permiso para aceptar un usuario en el sistema.

    # Agregar permisos a la sesión
    db.session.add(permiso_user_index)
    db.session.add(permiso_user_new)
    db.session.add(permiso_user_destroy)
    db.session.add(permiso_user_update)
    db.session.add(permiso_user_show)
    db.session.add(permiso_user_accept)

    # Permisos módulo 4 - equipo
    permiso_miembro_index = Permiso(nombre="miembro_index") #Permiso para acceder al listado de miembros
    permiso_miembro_show = Permiso(nombre="miembro_show") #Permiso para ver el detalle de un miembro
    permiso_miembro_create = Permiso(nombre="miembro_create") #Permiso para crear un nuevo miembro
    permiso_miembro_update = Permiso(nombre="miembro_update") #Permiso para actualizar un miembro
    permiso_miembro_destroy = Permiso(nombre="miembro_destroy") #Permiso para eliminar un miembro
    db.session.add(permiso_miembro_index)
    db.session.add(permiso_miembro_show)
    db.session.add(permiso_miembro_create)
    db.session.add(permiso_miembro_update)
    db.session.add(permiso_miembro_destroy)
    

    # Permisos módulo 5 - Pagos
    permiso_pagos_index = Permiso(nombre="pagos_index") #Permiso para acceder al listado de pagos
    permiso_pagos_show = Permiso(nombre="pagos_show") #Permiso para ver el detalle de un pago
    permiso_pagos_update = Permiso(nombre="pagos_update") #Permiso para actualizar un pago
    permiso_pagos_create = Permiso(nombre="pagos_create") #Permiso para crear un pago
    permiso_pagos_destroy = Permiso(nombre="pagos_destroy") #Permiso para eliminar un pago
    # Agregar permisos a la sesión
    db.session.add(permiso_pagos_index)
    db.session.add(permiso_pagos_show)
    db.session.add(permiso_pagos_update)
    db.session.add(permiso_pagos_create)
    db.session.add(permiso_pagos_destroy)


    # Permisos módulo 6 - J&A
    permiso_ja_index = Permiso(nombre="ja_index") #Permiso para acceder al listado de J&A
    permiso_ja_show = Permiso(nombre="ja_show") #Permiso para ver el detalle de un J&A	
    permiso_ja_update = Permiso(nombre="ja_update") #Permiso para actualizar un J&A
    permiso_ja_create = Permiso(nombre="ja_create") #Permiso para crear un nuevo J&A
    permiso_ja_destroy = Permiso(nombre="ja_destroy") #Permiso para eliminar un J&A
    # Agregar permisos a la sesión
    db.session.add(permiso_ja_index)
    db.session.add(permiso_ja_show)
    db.session.add(permiso_ja_update)
    db.session.add(permiso_ja_create)
    db.session.add(permiso_ja_destroy)


    # Permisos módulo 7 - cobros
    permiso_cobros_index = Permiso(nombre="cobros_index") #Permiso para acceder al listado de cobros
    permiso_cobros_show = Permiso(nombre="cobros_show") #Permiso para ver el detalle de un cobro
    permiso_cobros_create = Permiso(nombre="cobros_create") #Permiso para crear un nuevo cobro
    permiso_cobros_update = Permiso(nombre="cobros_update") #Permiso para actualizar un cobro
    permiso_cobros_destroy = Permiso(nombre="cobros_destroy") #Permiso para eliminar un cobro
    # Agregar permisos a la sesión
    db.session.add(permiso_cobros_index)
    db.session.add(permiso_cobros_show)
    db.session.add(permiso_cobros_create)
    db.session.add(permiso_cobros_update)
    db.session.add(permiso_cobros_destroy)


    # Permisos módulo 8 - ecuestre
    permiso_ecuestre_index = Permiso(nombre="ecuestre_index") #Permiso para acceder al listado de ecuestres
    permiso_ecuestre_show = Permiso(nombre="ecuestre_show") #Permiso para ver el detalle de un ecuestre
    permiso_ecuestre_update = Permiso(nombre="ecuestre_update") #Permiso para actualizar un ecuestre
    permiso_ecuestre_create = Permiso(nombre="ecuestre_create") #Permiso para crear un nuevo ecuestre
    permiso_ecuestre_destroy = Permiso(nombre="ecuestre_destroy") #Permiso para eliminar un ecuestre
    # Agregar permisos a la sesión
    db.session.add(permiso_ecuestre_index)
    db.session.add(permiso_ecuestre_show)
    db.session.add(permiso_ecuestre_update)
    db.session.add(permiso_ecuestre_create)
    db.session.add(permiso_ecuestre_destroy)

    # Permisos módulo 1 (TP - II) - Articulo
    permiso_contenido_index = Permiso(nombre='contenido_index')
    permiso_contenido_show = Permiso(nombre='contenido_show')
    permiso_contenido_update = Permiso(nombre='contenido_update')
    permiso_contenido_create = Permiso(nombre='contenido_create')
    permiso_contenido_destroy = Permiso(nombre='contenido_destroy')
    # Agregar permisos a la sesión
    db.session.add(permiso_contenido_index)
    db.session.add(permiso_contenido_show)
    db.session.add(permiso_contenido_update)
    db.session.add(permiso_contenido_create)
    db.session.add(permiso_contenido_destroy)
    
    # Permisos módulo 3 (TP - II) - Contacto
    permiso_consulta_index = Permiso(nombre="consulta_index") #Permiso para acceder al listado de consultas
    permiso_consulta_show = Permiso(nombre="consulta_show") #Permiso para ver el detalle de una consulta
    permiso_consulta_update = Permiso(nombre="consulta_update") #Permiso para actualizar una consulta
    permiso_consulta_create = Permiso(nombre="consulta_create") #Permiso para crear una consulta
    permiso_consulta_destroy = Permiso(nombre="consulta_destroy") #Permiso para eliminar una consulta
    # Agregar permisos a la sesión
    db.session.add(permiso_consulta_index)
    db.session.add(permiso_consulta_show)
    db.session.add(permiso_consulta_update)
    db.session.add(permiso_consulta_create)
    db.session.add(permiso_consulta_destroy)

    # Asignación de permisos al rol Administración.
    rol_administracion.permisos.extend([
        permiso_user_accept,
        permiso_miembro_create,
        permiso_miembro_destroy,
        permiso_miembro_index,
        permiso_miembro_show,
        permiso_miembro_update,
        permiso_pagos_index,
        permiso_pagos_show,
        permiso_pagos_update,
        permiso_pagos_create,
        permiso_pagos_destroy,
        permiso_ja_index,
        permiso_ja_create,
        permiso_ja_destroy,
        permiso_ja_show,
        permiso_ja_update,
        permiso_cobros_index,
        permiso_cobros_show,
        permiso_cobros_create,
        permiso_cobros_destroy,
        permiso_cobros_update,
        permiso_ecuestre_index,
        permiso_ecuestre_show,
        permiso_consulta_index,
        permiso_consulta_show,
        permiso_consulta_update,
        permiso_consulta_create,
        permiso_consulta_destroy,
        permiso_contenido_index,
        permiso_contenido_show,
        permiso_contenido_update,
        permiso_contenido_create,
        permiso_contenido_destroy
    ])


    # Asignación de permisos al rol Técnica.
    rol_tecnica.permisos.extend([
        permiso_ja_index,
        permiso_ja_create,
        permiso_ja_destroy,
        permiso_ja_show,
        permiso_ja_update,
        permiso_cobros_index,
        permiso_cobros_show,
        permiso_ecuestre_index,
        permiso_ecuestre_show
    ])


    # Asignación de permisos al rol Ecuestre.
    rol_ecuestre.permisos.extend([
        permiso_ja_index,
        permiso_ja_show,
        permiso_ecuestre_index,
        permiso_ecuestre_show,
        permiso_ecuestre_update,
        permiso_ecuestre_create,
        permiso_ecuestre_destroy
    ])

    # Almacenamiento de las tablas en la BD.
    db.session.commit()
    print("Tablas creadas correctamente.")