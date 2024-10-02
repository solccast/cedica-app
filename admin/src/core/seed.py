from src.core import auth
from src.core import equipo
from src.core.equipo.miembro import Profesion, PuestoLaboral, Condicion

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