from src.core.amazonas.amazonas import Propuesta_Institucional
from src.core import equipo
from src.core.equipo.miembro import Condicion, Profesion, PuestoLaboral
from src.core.users.models.usuario import Usuario
from src.core.cobros.models.cobro import Cobro
from src.core.amazonas import create_amazona
from src.core.users.services.services import crear_usuario
from src.core.cobros.services.services import crear_cobro
from src.core.horses.services.services import crear_caballo
from src.core.payments import create_pago
from src.core.payments.models.pay import TipoPago
from src.core.board import create_article
from datetime import datetime

def run():
    """
        La idea de este metodo es crear datos prefijados en la base de datos de modo que no haya que 
        crearlos de cero a mano 
    """
    for i in range(1, 10):
        usuario = {
            'email': f"{i}@example.com",
            'alias': f"Ecuestre{i}",
            'password': f"contraseña{i}",
            'bloqueado': False,
            'rol_id': (i % 5) + 1
        }
        crear_usuario(usuario)
    print("Usuarios creados correctamente.")


    miembro_prueba1 = equipo.create_miembro(
        nombre="Tomas",
        apellido="Perez",
        dni="10045678",
        domicilio="Calle falsa 123",
        email="perez.tomi@mailprueba.com",
        localidad="CABA",
        telefono="1004567891",
        fecha_inicio="2021-01-01",
        nombre_contacto_emergencia="Sofia Lopez",
        telefono_contacto_emergencia="3929255422",
        profesion=Profesion.PSICOLOGO,
        puesto_laboral=PuestoLaboral.ADMINISTRATIVO,
        obra_social="OSDE",
        nro_afiliado=123456,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro_prueba2 = equipo.create_miembro(
        nombre="Pedro",
        apellido="Gomez",
        dni="87654321",
        domicilio="Calle verdadera 456",
        email="gomez@mail.com",
        localidad="CABA",
        telefono="9876543212",
        fecha_inicio="2021-01-01",
        nombre_contacto_emergencia="Clara",
        telefono_contacto_emergencia="3955891122",
        profesion=Profesion.PSICOLOGO,
        puesto_laboral=PuestoLaboral.ADMINISTRATIVO,
        obra_social="OSDE",
        nro_afiliado=654321,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro3 = equipo.create_miembro(
        nombre="Juan",
        apellido="Perez",
        dni="13345670",
        email="pruebajuan@mailprueba.com",
        domicilio="Calle falsa 123",
        localidad="CABA",
        telefono="1234567891",
        fecha_inicio="2021-01-01",
        nombre_contacto_emergencia="Lucas Lopez",
        telefono_contacto_emergencia="5832566999",
        profesion=Profesion.PSICOLOGO,
        puesto_laboral=PuestoLaboral.ADMINISTRATIVO,
        obra_social="OSDE",
        nro_afiliado=123456,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )
    

    miembro5 = equipo.create_miembro(
        nombre="Miguel",
        apellido="Rodriguez",
        dni="56783312",
        email="miguel.rodriguez@mailprueba.com",
        domicilio="Bv. Oroño 3200",
        localidad="Rosario",
        telefono="3417890123",
        fecha_inicio="2019-09-18",
        nombre_contacto_emergencia="Pedro Rodriguez",
        telefono_contacto_emergencia="3929588622",
        profesion=Profesion.TERAPISTA_OCUPACIONAL,
        puesto_laboral=PuestoLaboral.AUXILIAR_DE_PISTA,
        obra_social="Galeno",
        nro_afiliado=123987,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=False
    )

    miembro6 = equipo.create_miembro(
        nombre="Julia",
        apellido="Mendez",
        dni="67890123",
        email="julia.mendez@mailprueba.com",
        domicilio="Av. Belgrano 800",
        localidad="San Miguel",
        telefono="1167890123",
        fecha_inicio="2022-01-15",
        nombre_contacto_emergencia="Patricia Mendez",
        telefono_contacto_emergencia="3923293111",
        profesion=Profesion.PSICOLOGO,
        puesto_laboral=PuestoLaboral.CONDUCTOR,
        obra_social="Osde",
        nro_afiliado=654987,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro7 = equipo.create_miembro(
        nombre="Roberto",
        apellido="Sanchez",
        dni="78901234",
        email="roberto.sanchez@mailprueba.com",
        domicilio="Calle Rivadavia 123",
        localidad="La Plata",
        telefono="2217891234",
        fecha_inicio="2020-02-10",
        nombre_contacto_emergencia="Tomas Sanchez",
        telefono_contacto_emergencia="3121222200",
        profesion=Profesion.VETERINARIO,
        puesto_laboral=PuestoLaboral.HERRERO,
        obra_social="IOMA",
        nro_afiliado=321654,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro8 = equipo.create_miembro(
        nombre="Andrea",
        apellido="Diaz",
        dni="89012345",
        email="andrea.diaz@mailprueba.com",
        domicilio="Ruta 8 Km 105",
        localidad="San Isidro",
        telefono="1178901234",
        fecha_inicio="2023-08-25",
        nombre_contacto_emergencia="Lucia Diaz",
        telefono_contacto_emergencia="3929311199",
        profesion=Profesion.DOCENTE,
        puesto_laboral=PuestoLaboral.DOMADOR,
        obra_social="Osde",
        nro_afiliado=789654,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro9 = equipo.create_miembro(
        nombre="Mariano",
        apellido="Romero",
        dni="90123456",
        email="mariano.romero@mailprueba.com",
        domicilio="Av. Perón 2020",
        localidad="Tigre",
        telefono="1156784321",
        fecha_inicio="2021-06-10",
        nombre_contacto_emergencia="Yazmin",
        telefono_contacto_emergencia="3900312266",
        profesion=Profesion.PSICOMOTRICISTA,
        puesto_laboral=PuestoLaboral.AUXILIAR_DE_MANTEMIENTO,
        obra_social="Galeno",
        nro_afiliado=654789,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro10 = equipo.create_miembro(
        nombre="Valeria",
        apellido="Ruiz",
        dni="01234567",
        email="valeria.ruiz@mailprueba.com",
        domicilio="Calle San Martín 400",
        localidad="Quilmes",
        telefono="1154321234",
        fecha_inicio="2020-10-05",
        nombre_contacto_emergencia="Placido",
        telefono_contacto_emergencia="0113933255",
        profesion=Profesion.PROFESOR,
        puesto_laboral=PuestoLaboral.ENTRENADOR_DE_CABALLOS,
        obra_social="Swiss Medical",
        nro_afiliado=789321,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=False
    )

    miembro11 = equipo.create_miembro(
        nombre="Emilia",
        apellido="Castro",
        dni="10234567",
        email="emilia.castro@mailprueba.com",
        domicilio="Av. Las Heras 1500",
        localidad="Corrientes",
        telefono="3794321123",
        fecha_inicio="2021-04-20",
        nombre_contacto_emergencia="Sol Castro",
        telefono_contacto_emergencia="3902324511",
        profesion=Profesion.VETERINARIO,
        puesto_laboral=PuestoLaboral.VETERINARIO,
        obra_social="OSDE",
        nro_afiliado=998877,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro12 = equipo.create_miembro(
        nombre="Esteban",
        apellido="Cabrera",
        dni="23456789",
        email="esteban.cabrera@mailprueba.com",
        domicilio="Av. Colon 987",
        localidad="Mar del Plata",
        telefono="2234321678",
        fecha_inicio="2023-09-11",
        nombre_contacto_emergencia="Martin Cabrera",
        telefono_contacto_emergencia="3929232331",
        profesion=Profesion.OTRO,
        puesto_laboral=PuestoLaboral.ADMINISTRATIVO,
        obra_social="IOMA",
        nro_afiliado=774455,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro13 = equipo.create_miembro(
        nombre="Manuel",
        apellido="Silva",
        dni="12335678",
        email="manuel.silva@mailprueba.com",
        domicilio="Calle 13 Nro 456",
        localidad="San Juan",
        telefono="2644321678",
        fecha_inicio="2020-07-23",
        nombre_contacto_emergencia="Juan Silva",
        telefono_contacto_emergencia="3956672452",
        profesion=Profesion.PSICOPEDAGOGO,
        puesto_laboral=PuestoLaboral.PROFESOR_DE_EQUITACION,
        obra_social="Sancor",
        nro_afiliado=112233,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro14 = equipo.create_miembro(
        nombre="Adriana",
        apellido="Aguirre",
        dni="34567890",
        email="adriana.aguirre@mailprueba.com",
        domicilio="Av. Roca 789",
        localidad="Bariloche",
        telefono="2944321456",
        fecha_inicio="2019-12-17",
        nombre_contacto_emergencia="Pedro Aguirre",
        telefono_contacto_emergencia="3929290011",
        profesion=Profesion.MEDICO,
        puesto_laboral=PuestoLaboral.TERAPEUTA,
        obra_social="Swiss Medical",
        nro_afiliado=889911,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=False
    )

    miembro16 = equipo.create_miembro(
        nombre="Lucía",
        apellido="Benítez",
        dni="34561234",
        email="lucia.benitez@mailprueba.com",
        domicilio="Av. Corrientes 1234",
        localidad="CABA",
        telefono="1145678901",
        fecha_inicio="2023-04-17",
        nombre_contacto_emergencia="Valeria",
        telefono_contacto_emergencia="3929565777",
        profesion=Profesion.PSICOPEDAGOGO,
        puesto_laboral=PuestoLaboral.AUXILIAR_DE_MANTEMIENTO,
        obra_social="Galeno",
        nro_afiliado=123456,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro17 = equipo.create_miembro(
        nombre="Diego",
        apellido="Salinas",
        dni="56782345",
        email="diego.salinas@mailprueba.com",
        domicilio="Calle Las Flores 432",
        localidad="Córdoba",
        telefono="3516543210",
        fecha_inicio="2021-08-05",
        nombre_contacto_emergencia="Marta Salinas",
        telefono_contacto_emergencia="3925455544",
        profesion=Profesion.TERAPISTA_OCUPACIONAL,
        puesto_laboral=PuestoLaboral.HERRERO,
        obra_social="Sancor",
        nro_afiliado=987123,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro18 = equipo.create_miembro(
        nombre="Verónica",
        apellido="Dominguez",
        dni="67891234",
        email="veronica.dominguez@mailprueba.com",
        domicilio="Calle San Martín 987",
        localidad="Rosario",
        telefono="3419876543",
        fecha_inicio="2020-09-11",
        nombre_contacto_emergencia="Daniela Dominguez",
        telefono_contacto_emergencia="2212945577",
        profesion=Profesion.FONOAUDIOLOGO,
        puesto_laboral=PuestoLaboral.DOMADOR,
        obra_social="IOMA",
        nro_afiliado=456789,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro19 = equipo.create_miembro(
        nombre="Alfredo",
        apellido="Vega",
        dni="78903214",
        email="alfredo.vega@mailprueba.com",
        domicilio="Ruta Nacional 8 Km 80",
        localidad="Pilar",
        telefono="2304321567",
        fecha_inicio="2022-02-28",
        nombre_contacto_emergencia="Renata Vega",
        telefono_contacto_emergencia="1119292277",
        profesion=Profesion.PSICOLOGO,
        puesto_laboral=PuestoLaboral.TERAPEUTA,
        obra_social="Swiss Medical",
        nro_afiliado=321789,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True,
        usuario_id=3
    )

    miembro20 = equipo.create_miembro(
        nombre="María",
        apellido="Ramírez",
        dni="80002345",
        email="maria.ramirez@mailprueba.com",
        domicilio="Av. Santa Fe 987",
        localidad="Quilmes",
        telefono="1143219876",
        fecha_inicio="2023-07-01",
        nombre_contacto_emergencia="Sofia",
        telefono_contacto_emergencia="3929292266",
        profesion=Profesion.VETERINARIO,
        puesto_laboral=PuestoLaboral.VETERINARIO,
        obra_social="Galeno",
        nro_afiliado=654987,
        condicion=Condicion.VOLUNTARIO,
        activo=True,
        usuario_id=4
    )

    miembro21 = equipo.create_miembro(
        nombre="Claudio",
        apellido="Ponce",
        dni="91113456",
        email="claudio.ponce@mailprueba.com",
        domicilio="Calle Rivadavia 123",
        localidad="San Juan",
        telefono="2644321765",
        fecha_inicio="2022-11-10",
        nombre_contacto_emergencia="Sofia Ponce",
        telefono_contacto_emergencia="3929292236",
        profesion=Profesion.PROFESOR,
        puesto_laboral=PuestoLaboral.PROFESOR_DE_EQUITACION,
        obra_social="Osde",
        nro_afiliado=879654,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro22 = equipo.create_miembro(
        nombre="Cecilia",
        apellido="Fernandez",
        dni="01234598",
        email="cecilia.fernandez@mailprueba.com",
        domicilio="Av. Alem 120",
        localidad="Bahía Blanca",
        telefono="2914561234",
        fecha_inicio="2021-06-17",
        nombre_contacto_emergencia="Elena Fernandez",
        telefono_contacto_emergencia="3539582785",
        profesion=Profesion.PSICOMOTRICISTA,
        puesto_laboral=PuestoLaboral.AUXILIAR_DE_PISTA,
        obra_social="IOMA",
        nro_afiliado=445678,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro23 = equipo.create_miembro(
        nombre="Gustavo",
        apellido="Sosa",
        dni="34511190",
        email="gustavo.sosa@mailprueba.com",
        domicilio="Calle Falsa 432",
        localidad="Mar del Plata",
        telefono="2234567890",
        fecha_inicio="2020-04-03",
        nombre_contacto_emergencia="Sosa Gustavo",
        telefono_contacto_emergencia="1109292277",
        profesion=Profesion.DOCENTE,
        puesto_laboral=PuestoLaboral.ENTRENADOR_DE_CABALLOS,
        obra_social="Osde",
        nro_afiliado=554321,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    miembro24 = equipo.create_miembro(
        nombre="Marta",
        apellido="Herrera",
        dni="50089012",
        email="marta.herrera@mailprueba.com",
        domicilio="Av. San Juan 876",
        localidad="Salta",
        telefono="3876543210",
        fecha_inicio="2023-05-25",
        nombre_contacto_emergencia="Celeste Herrera",
        telefono_contacto_emergencia="3929292277",
        profesion=Profesion.PSICOPEDAGOGO,
        puesto_laboral=PuestoLaboral.DOCENTE_DE_CAPACITACION,
        obra_social="Galeno",
        nro_afiliado=987654,
        condicion=Condicion.VOLUNTARIO,
        activo=True
    )

    miembro25 = equipo.create_miembro(
        nombre="Raúl",
        apellido="López",
        dni="67777123",
        email="raul.lopez@mailprueba.com",
        domicilio="Calle Sarmiento 101",
        localidad="Mendoza",
        telefono="2619876543",
        fecha_inicio="2022-10-12",
        nombre_contacto_emergencia="Juan López",
        telefono_contacto_emergencia="3929292277",
        profesion=Profesion.MEDICO,
        puesto_laboral=PuestoLaboral.CONDUCTOR,
        obra_social="Sancor",
        nro_afiliado=765432,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )
    print("Miembros creados correctamente.")


    create_amazona(nombre="Maria", apellido="Lopez", dni="12345678", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=False, beca_observaciones="",porcentaje_beca="30",nro_afiliado=1, obra_social="IOMA", profesionales_asociados="Gustavo Lynch", posee_pension=True, tipo_pension="Nacional", posee_asignacion=False, certificado_discapacidad=False, dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.HIPOTERAPIA.value)
    create_amazona(nombre="Isabel", apellido="Lopez", dni="12345671", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=False, beca_observaciones="",porcentaje_beca="30",nro_afiliado=2, obra_social="PAMI", profesionales_asociados="Pedro Almeda", posee_pension=True, tipo_pension="Nacional", posee_asignacion=False, certificado_discapacidad=False, dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.DEPORTE_ECUESTRE_ADAPTADO.value)
    create_amazona(nombre="Inti", apellido="Lopez", dni="12345672", edad=59, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=False, beca_observaciones="",porcentaje_beca="30",nro_afiliado=3, obra_social="OSDE", profesionales_asociados="Franco Castro", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False, dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.EQUITACION.value)
    create_amazona(nombre="Rosa", apellido="Lopez", dni="12345673", edad=65, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=4, obra_social="OSECAC", profesionales_asociados="Lautaro Perrote", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, diagnostico_disc="Discapacidad Intelectual", tipo_disc='Sensorial', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.EQUITACION.value)
    create_amazona(nombre="Ximena", apellido="Lopez", dni="12345674", edad=62, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=5, obra_social="OSECAC", profesionales_asociados="Ricarda Presiado", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, diagnostico_disc="Discapacidad Intelectual", tipo_disc='Motora', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.EQUITACION.value)
    create_amazona(nombre="Jaime", apellido="Lopez", dni="12345675", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=False, beca_observaciones="",porcentaje_beca="30",nro_afiliado=6, obra_social="IOMA", profesionales_asociados="Graciela Kulinscyk", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, diagnostico_disc="Síndrome de Down", tipo_disc='Motora', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.EQUITACION.value)
    create_amazona(nombre="Agustin", apellido="Lanzini", dni="12345676", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=7, obra_social="IOMA", profesionales_asociados="Sol Navarro", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, diagnostico_disc="Trastorno del Aprendizaje", tipo_disc='Motora', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.HIPOTERAPIA.value)
    create_amazona(nombre="Franco", apellido="Alario", dni="12345677", edad=49, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=8, obra_social="IOMA", profesionales_asociados="Claudio Pez", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, diagnostico_disc="Trastorno del Aprendizaje", tipo_disc='Mental', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.HIPOTERAPIA.value)
    create_amazona(nombre="Pedro", apellido="Berro", dni="12345688", edad=29, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=9, obra_social="IOMA", profesionales_asociados="Lida Rivero", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, tiene_deuda=True, diagnostico_disc="Trastorno del Aprendizaje", tipo_disc='Viseral', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.MONTA_TERAPEUTICA.value)
    create_amazona(nombre="Asano", apellido="Luzuriaga", dni="12345679", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=11, obra_social="IOMA", profesionales_asociados="Elon Musk", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, tiene_deuda=True, diagnostico_disc="Trastorno del Aprendizaje", tipo_disc='Motora', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.MONTA_TERAPEUTICA.value)
    create_amazona(nombre="Carmen", apellido="Leides", dni="12345178", edad=23, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=10, obra_social="PAMI", profesionales_asociados="Gerardo Plitz", posee_pension=False, posee_asignacion=False, certificado_discapacidad=True, tiene_deuda=True, diagnostico_disc="Psicosis", tipo_disc='Mental', dias_de_trabajo=["Lunes", "Miércoles", "Viernes"], trabajo_profesion=Propuesta_Institucional.ACTIVIDADES_RECREATIVAS.value)
    print("Amazonas creados correctamente.")


    caballo1 = crear_caballo({
        "nombre":"Relámpago",
        "fecha_nacimiento":"2018-5-10",
        "genero":"Macho",
        "raza":"Pura Sangre",
        "pelaje":"Negro",
        "tipo_adquisicion":"Compra",
        "fecha_ingreso": "2021-3-15",
        "ubicacion_asignada": "Establo 1",
        "entrenadores":["Juan Pérez", "Carlos López"],
        "actividad_asignada": "Monta Terapeutica"
    })

    caballo2= crear_caballo({
        "nombre":"Nube",
        "fecha_nacimiento":"2020-7-22",
        "genero":"Hembra",
        "raza":"Criollo",
        "pelaje":"Blanco",
        "tipo_adquisicion":"Donación",
        "fecha_ingreso":"2022-4-12",
        "ubicacion_asignada":"Establo 3",
        "entrenadores":["Ana Martínez"],
        "actividad_asignada":"Equitación"
    })

    caballo3= crear_caballo({
        "nombre": "Tormenta",
        "fecha_nacimiento": "2021-3-15",
        "genero":"Macho",
        "raza":"Mestizo",
        "pelaje":"Gris",
        "tipo_adquisicion":"Rescate",
        "fecha_ingreso":"2023-1-8",
        "ubicacion_asignada":"Paddock 2",
        "entrenadores":["Luis González", "María García"],
        "actividad_asignada":""
    })
    

    for i in range(1, 10):
        cobro = {
            'medio_pago': "EFECTIVO" if i % 2 == 0 else "TARJETA_CREDITO",
            'monto': 1000 * i,
            'observaciones': f"Cobro número {i}",
            'recibido_por_id': 1 if i % 2 == 0 else 2,
            'amazona_id': 1 if i % 2 == 0 else 2,
            'tiene_deuda': False
        }
        crear_cobro(cobro)
    print("Cobros creados correctamente.")

    """Artículos de prueba."""
    test_articles = [
        {
            'title': 'Cómo aprender Python',
            'summary': 'En este artículo, exploraremos cómo aprender Python desde cero.',
            'content': 'Contenido completo sobre cómo aprender Python, incluyendo recursos, consejos y ejercicios.',
            'author': 'Juan Pérez',
            'status': 'Publicado',
            'published_at': datetime(2024, 11, 15)
        },
        {
            'title': 'Introducción a las bases de datos',
            'summary': 'Este artículo ofrece una visión general de las bases de datos y su importancia.',
            'content': 'Contenido sobre bases de datos, tipos, normalización, etc.',
            'author': 'María García',
            'status': 'Publicado',
            'published_at': datetime(2024, 11, 16)
        },
        {
            'title': 'Desarrollando aplicaciones con Flask',
            'summary': 'Aprende a desarrollar aplicaciones web utilizando Flask y Python.',
            'content': 'Contenido sobre Flask, desde la instalación hasta la creación de aplicaciones web completas.',
            'author': 'Carlos López',
            'status': 'Borrador',
            'published_at': datetime(2024, 11, 17)
        },
        {
            'title': 'Novedades sobre la temporada de verano en Cedica',
            'summary': 'Descubre las novedades y actividades de la temporada de verano 2024 que ofrece Cedica.',
            'content': 'Morbi tempor scelerisque placerat. Integer vitae imperdiet est. Phasellus tempor diam diam, nec mattis metus scelerisque sed. Sed neque diam, consectetur a vestibulum at, maximus efficitur magna. Quisque sollicitudin diam non elit placerat, vitae elementum metus sagittis.',
            'author': 'José Martínez',
            'status': 'Publicado',
            'published_at': datetime(2024, 11, 18)
        },
        {
            'title': 'Cómo mejorar tu rendimiento en la equitación',
            'summary': 'Consejos y recomendaciones para mejorar tu rendimiento en la equitación.',
            'content': 'Phasellus sed mi elementum, bibendum velit et, porta lorem. Sed scelerisque, elit in posuere ullamcorper, turpis nibh maximus tellus, eu faucibus nibh diam eu dolor. Vivamus nec ante condimentum, venenatis ipsum eget, dictum lacus. Cras et augue aliquam, consequat nisl eget, semper nisi. Sed finibus, nunc egestas maximus accumsan, arcu lectus rutrum ex, vel fringilla ipsum ipsum eget diam. Cras vitae ultrices tellus. Proin bibendum mi quis congue suscipit. ',
            'author': 'José Martínez',
            'status': 'Publicado',
            'published_at': datetime(2024, 11, 19)
        },
        {
            'title': 'Beneficios de la equinoterapia',
            'summary': 'Descubre los beneficios de la equinoterapia y cómo puede ayudarte.',
            'content': 'Sed nec nunc nec est tincidunt varius. Nulla facilisi. Sed eget nisl eget. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam nec nunc nec est tincidunt varius. Nulla facilisi. Sed eget nisl eget. Lorem ipsum dolor sit amet, consectetur adipiscing elit.',
            'author': 'Laura Fernández',
            'status': 'Publicado',
            'published_at': datetime(2024, 11, 20)
        },
        {
            'title': 'Información importante sobre la temporada de invierno',
            'summary': 'Información relevante sobre la temporada de invierno en Cedica.',
            'content': 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam nec nunc nec est tincidunt varius. Nulla facilisi. Sed eget nisl eget. Lorem ipsum dolor sit amet, consectetur adipiscing elit. Nullam nec nunc nec est tincidunt varius. Nulla facilisi. Sed eget nisl eget. Lorem ipsum dolor sit amet, consectetur adipiscing elit.',
            'author': 'Laura Fernández',
            'status': 'Borrador'
        }
    ]
    for article_data in test_articles:
        article = create_article(**article_data)
        print(f"Artículo creado: {article.title}")

    test_pagos = [{
        "monto":1500.0,
        "fecha_pago":datetime(2024, 11, 15),
        "tipo_pago":TipoPago.GASTOS_VARIOS,
        "descripcion":"Compra de insumos"
    },{
        "monto":2000.0,
        "fecha_pago":datetime(2024, 11, 16),
        "tipo_pago":TipoPago.GASTOS_VARIOS,
        "descripcion":"Compra de alimentos"
    },{
        "monto":23200.05,
        "fecha_pago":datetime(2024, 11, 17),
        "tipo_pago":TipoPago.GASTOS_VARIOS,
        "descripcion":"Compra de medicamentos"
    },{
        "monto":1000.0,
        "fecha_pago":datetime(2024, 11, 18),
        "tipo_pago":TipoPago.GASTOS_VARIOS,
        "descripcion":"Compra de insumos"
    },{
        "monto":500.0,
        "fecha_pago":datetime(2024, 11, 19),
        "tipo_pago":TipoPago.PROVEEDOR,
        "descripcion":"Pago a proveedor1"
    }, {
        "monto": 1000.0,
        "fecha_pago": datetime(2024, 11, 20),
        "tipo_pago": TipoPago.PROVEEDOR,
        "descripcion": "Pago a proveedor2"
    },{
        "monto": 138000.0,
        "fecha_pago": datetime(2024, 11, 21),
        "tipo_pago": TipoPago.HONORARIOS,
        "descripcion": "Pago a profesional del día 20/11",
        "beneficiario_id": 4,
    },{
        "monto": 1000.0,
        "fecha_pago": datetime(2024, 11, 22),
        "tipo_pago": TipoPago.HONORARIOS,
        "descripcion": "Pago a profesional del día 21/11",
        "beneficiario_id": 5,
    }, {
        "monto": 150000.0,
        "fecha_pago": datetime(2024, 11, 23),
        "tipo_pago": TipoPago.HONORARIOS,
        "descripcion": "Pago a profesional del día 22/11",
        "beneficiario_id": 6,
    },{
        "monto": 690000.0,
        "fecha_pago": datetime(2024, 11, 24),
        "tipo_pago": TipoPago.HONORARIOS,
        "descripcion": "Pago a profesional del día 23/11",
        "beneficiario_id": 7,
    }]

    for pago in test_pagos:
        p = create_pago(**pago)
        print(f"Pago creado: {p.descripcion}")

