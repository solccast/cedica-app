from src.core import equipo
from src.core.equipo.miembro import  Condicion, Profesion, PuestoLaboral
from src.core.models.amazonas import create_amazona


def run():
    """
        La idea de este metodo es crear datos prefijados en la base de datos de modo que no haya que 
        crearlos de cero a mano ;)
    """
    miembro_prueba1 = equipo.create_miembro(
        nombre="Tomas",
        apellido="Perez",
        dni="10045678",
        domicilio="Calle falsa 123",
        email="probanding@mailsito",
        localidad="CABA",
        telefono="100456789",
        fecha_inicio="2021-01-01",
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
        telefono="987654321",
        fecha_inicio="2021-01-01",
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
        dni="133456708",
        email="pruebajuan@mailsito",
        domicilio="Calle falsa 123",
        localidad="CABA",
        telefono="123456789",
        fecha_inicio="2021-01-01",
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
        email="miguel.rodriguez@mailsito",
        domicilio="Bv. Oroño 3200",
        localidad="Rosario",
        telefono="3417890123",
        fecha_inicio="2019-09-18",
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
        email="julia.mendez@mailsito",
        domicilio="Av. Belgrano 800",
        localidad="San Miguel",
        telefono="1167890123",
        fecha_inicio="2022-01-15",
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
        email="roberto.sanchez@mailsito",
        domicilio="Calle Rivadavia 123",
        localidad="La Plata",
        telefono="2217891234",
        fecha_inicio="2020-02-10",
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
        email="andrea.diaz@mailsito",
        domicilio="Ruta 8 Km 105",
        localidad="San Isidro",
        telefono="1178901234",
        fecha_inicio="2023-08-25",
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
        email="mariano.romero@mailsito",
        domicilio="Av. Perón 2020",
        localidad="Tigre",
        telefono="1156784321",
        fecha_inicio="2021-06-10",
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
        email="valeria.ruiz@mailsito",
        domicilio="Calle San Martín 400",
        localidad="Quilmes",
        telefono="1154321234",
        fecha_inicio="2020-10-05",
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
        email="emilia.castro@mailsito",
        domicilio="Av. Las Heras 1500",
        localidad="Corrientes",
        telefono="3794321123",
        fecha_inicio="2021-04-20",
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
        email="esteban.cabrera@mailsito",
        domicilio="Av. Colon 987",
        localidad="Mar del Plata",
        telefono="2234321678",
        fecha_inicio="2023-09-11",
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
        email="manuel.silva@mailsito",
        domicilio="Calle 13 Nro 456",
        localidad="San Juan",
        telefono="2644321678",
        fecha_inicio="2020-07-23",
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
        email="adriana.aguirre@mailsito",
        domicilio="Av. Roca 789",
        localidad="Bariloche",
        telefono="2944321456",
        fecha_inicio="2019-12-17",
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
        email="lucia.benitez@mailsito",
        domicilio="Av. Corrientes 1234",
        localidad="CABA",
        telefono="1145678901",
        fecha_inicio="2023-04-17",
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
        email="diego.salinas@mailsito",
        domicilio="Calle Las Flores 432",
        localidad="Córdoba",
        telefono="3516543210",
        fecha_inicio="2021-08-05",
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
        email="veronica.dominguez@mailsito",
        domicilio="Calle San Martín 987",
        localidad="Rosario",
        telefono="3419876543",
        fecha_inicio="2020-09-11",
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
        email="alfredo.vega@mailsito",
        domicilio="Ruta Nacional 8 Km 80",
        localidad="Pilar",
        telefono="2304321567",
        fecha_inicio="2022-02-28",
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
        email="maria.ramirez@mailsito",
        domicilio="Av. Santa Fe 987",
        localidad="Quilmes",
        telefono="1143219876",
        fecha_inicio="2023-07-01",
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
        email="claudio.ponce@mailsito",
        domicilio="Calle Rivadavia 123",
        localidad="San Juan",
        telefono="2644321765",
        fecha_inicio="2022-11-10",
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
        email="cecilia.fernandez@mailsito",
        domicilio="Av. Alem 120",
        localidad="Bahía Blanca",
        telefono="2914561234",
        fecha_inicio="2021-06-17",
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
        email="gustavo.sosa@mailsito",
        domicilio="Calle Falsa 432",
        localidad="Mar del Plata",
        telefono="2234567890",
        fecha_inicio="2020-04-03",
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
        email="marta.herrera@mailsito",
        domicilio="Av. San Juan 876",
        localidad="Salta",
        telefono="3876543210",
        fecha_inicio="2023-05-25",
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
        email="raul.lopez@mailsito",
        domicilio="Calle Sarmiento 101",
        localidad="Mendoza",
        telefono="2619876543",
        fecha_inicio="2022-10-12",
        profesion=Profesion.MEDICO,
        puesto_laboral=PuestoLaboral.CONDUCTOR,
        obra_social="Sancor",
        nro_afiliado=765432,
        condicion=Condicion.PERSONAL_RENTADO,
        activo=True
    )

    print("Miembros creados")


    
    
    create_amazona(nombre="Maria", apellido="Lopez", dni="12345678", edad=25, fecha_nacimiento="1999-05-14", lugar_nacimiento="Buenos Aires, Buenos Aires", domicilio_actual="Calle Falsa 123, Depto 4, Buenos Aires, Buenos Aires", telefono_actual="123456789", contacto_emergencia="Juan Lopez", tel_emergencia="987654321")
    create_amazona(nombre="Laura", apellido="Perez", dni="23456789", edad=30, fecha_nacimiento="1994-08-20", lugar_nacimiento="Córdoba, Córdoba", domicilio_actual="Avenida Siempre Viva 456, Córdoba, Córdoba", telefono_actual="223456789", contacto_emergencia="Maria Perez", tel_emergencia="987654322")
    create_amazona(nombre="Sofia", apellido="Garcia", dni="34567890", edad=22, fecha_nacimiento="2002-02-10", lugar_nacimiento="Rosario, Santa Fe", domicilio_actual="Calle Corrientes 789, Rosario, Santa Fe", telefono_actual="323456789", contacto_emergencia="Pedro Garcia", tel_emergencia="987654323")
    create_amazona(nombre="Camila", apellido="Diaz", dni="45678901", edad=27, fecha_nacimiento="1997-12-03", lugar_nacimiento="La Plata, Buenos Aires", domicilio_actual="Calle 9 de Julio 123, La Plata, Buenos Aires", telefono_actual="423456789", contacto_emergencia="Juan Diaz", tel_emergencia="987654324")
    create_amazona(nombre="Valeria", apellido="Martinez", dni="56789012", edad=35, fecha_nacimiento="1989-11-22", lugar_nacimiento="Mendoza, Mendoza", domicilio_actual="Avenida Libertador 456, Mendoza, Mendoza", telefono_actual="523456789", contacto_emergencia="Ana Martinez", tel_emergencia="987654325")
    create_amazona(nombre="Gabriela", apellido="Fernandez", dni="67890123", edad=28, fecha_nacimiento="1996-01-18", lugar_nacimiento="San Miguel de Tucumán, Tucumán", domicilio_actual="Calle Independencia 789, Tucumán, Tucumán", telefono_actual="623456789", contacto_emergencia="Carlos Fernandez", tel_emergencia="987654326")
    create_amazona(nombre="Juliana", apellido="Rodriguez", dni="78901234", edad=33, fecha_nacimiento="1991-07-11", lugar_nacimiento="Salta, Salta", domicilio_actual="Calle San Martin 123, Salta, Salta", telefono_actual="723456789", contacto_emergencia="Jorge Rodriguez", tel_emergencia="987654327")
    create_amazona(nombre="Natalia", apellido="Gomez", dni="89012345", edad=26, fecha_nacimiento="1998-09-08", lugar_nacimiento="Santa Fe, Santa Fe", domicilio_actual="Calle Santa Fe 456, Santa Fe, Santa Fe", telefono_actual="823456789", contacto_emergencia="Laura Gomez", tel_emergencia="987654328")
    create_amazona(nombre="Lucia", apellido="Ramirez", dni="90123456", edad=31, fecha_nacimiento="1993-04-16", lugar_nacimiento="Mar del Plata, Buenos Aires", domicilio_actual="Avenida Colon 789, Mar del Plata, Buenos Aires", telefono_actual="923456789", contacto_emergencia="Sofia Ramirez", tel_emergencia="987654329")
    create_amazona(nombre="Alicia", apellido="Rios", dni="01234567", edad=29, fecha_nacimiento="1995-06-27", lugar_nacimiento="San Juan, San Juan", domicilio_actual="Calle Mitre 123, San Juan, San Juan", telefono_actual="102345678", contacto_emergencia="Julio Rios", tel_emergencia="987654330")
    print("Se crearon amazonas")
