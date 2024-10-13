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
        dni="12345678",
        domicilio="Calle falsa 123",
        email="probanding@mailsito",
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
        dni="12345678",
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
    
    print("Miembros creados")


    
    
    create_amazona(nombre="Maria", apellido="Lopez", dni="12345678", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=1, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Isabel", apellido="Lopez", dni="12345671", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=2, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Inti", apellido="Lopez", dni="12345672", edad=59, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=3, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Rosa", apellido="Lopez", dni="12345673", edad=65, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=4, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Ximena", apellido="Lopez", dni="12345674", edad=62, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=5, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Jaime", apellido="Lopez", dni="12345675", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=6, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Agustin", apellido="Lopez", dni="12345676", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=7, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Franco", apellido="Lopez", dni="12345677", edad=49, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=8, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Pedro", apellido="Lopez", dni="12345688", edad=29, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=9, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Asano", apellido="Lo", dni="12345679", edad=19, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=11, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    create_amazona(nombre="Carmen", apellido="Lop", dni="12345178", edad=23, provincia_nacimiento="Buenos Aires", localidad_nacimiento="Buenos Aires, Buenos Aires", numero_personal="011 421 2311", numero_de_emergencia="11 222-44123", calle_dir="1234 23", codigo_postal="B1884",nro_casa_dir="5721",nro_dpto="11", provincia_actual="Buenos Aires", localidad_actual="Villa Elisa", posee_beca=True, beca_observaciones="",porcentaje_beca="30",nro_afiliado=10, obra_social="IOMA", posee_pension=False, posee_asignacion=False, certificado_discapacidad=False)
    print("Se crearon amazonas")
