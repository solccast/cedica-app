from src.core import auth
from src.core import equipo
from src.core.equipo.miembro import Profesion, PuestoLaboral, Condicion
from src.core.models.amazonas import create_amazona


def run():
    """
        La idea de este metodo es crear datos prefijados en la base de datos de modo que no haya que 
        crearlos de cero a mano ;)
    """
    miembro_prueba1 = equipo.create_miembro(
        id=1,
        nombre="Juan",
        apellido="Perez",
        dni="12345678",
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

    miembro_prueba2 = equipo.create_miembro(
        id=2,
        nombre="Pedro",
        apellido="Gomez",
        dni="87654321",
        domicilio="Calle verdadera 456",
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

    test_user = auth.create_user(
        id=4,
        alias="Giovanni",
        email="giovanni.giorgio@gmail.com",
        password="123456"
    )

    user2 = auth.create_user(
        id=5,
        alias="Pablo",
        email="mail@prueba.com",
        password="789456"
    )

    miembro_sin_usuario = equipo.create_miembro(
        id=3,
        nombre="Juan",
        apellido="Perez",
        dni="12345678",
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
    
    print("User creado")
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