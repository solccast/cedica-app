from src.core.database import db
from flask_sqlalchemy import SQLAlchemy
from datetime import date


class Amazona(db.Model):
    __tablename__ = 'amazonas'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Datos personales
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    dni = db.Column(db.String(20), unique=True, nullable=False)
    edad = db.Column(db.Integer(), nullable=False)
    provincia_nacimiento = db.Column(db.String(200))  # localidad y provincia
    localidad_nacimiento = db.Column(db.String(200))  # localidad y provincia
    numero_personal = db.Column(db.String(200))  # localidad y provincia
    numero_de_emergencia = db.Column(db.String(20))  # localidad y provincia
    calle_dir = db.Column(db.String(20))  # localidad y provincia
    codigo_postal = db.Column(db.String(10), nullable=False)
    nro_casa_dir = db.Column(db.String(10), nullable=False)
    nro_dpto = db.Column(db.String(10), nullable=True)
    provincia_actual = db.Column(db.String(20), nullable=False)
    localidad_actual = db.Column(db.String(20), nullable=False)
    posee_beca = db.Column(db.Boolean, nullable=False)
    beca_observaciones = db.Column(db.String(200), nullable=True)
    porcentaje_beca = db.Column(db.String(3), nullable=True)
    certificado_discapacidad = db.Column(db.Boolean, nullable=True)
    tipo_disc = db.Column(db.String(200), nullable=True)
    diagnostico_disc = db.Column(db.String(200), nullable=True)
    descripcion_diagnostico = db.Column(db.String(200), nullable=True)
    posee_asignacion = db.Column(db.Boolean, nullable=False)
    auh = db.Column(db.Boolean, nullable=True)
    auh_disc = db.Column(db.Boolean, nullable=True)
    au_ayuda_escolar = db.Column(db.Boolean, nullable=True)
    posee_pension = db.Column(db.Boolean, nullable=False)
    tipo_pension = db.Column(db.String(200), nullable=True)
    obra_social = db.Column(db.String(200), nullable=False)
    nro_afiliado = db.Column(db.Integer(), nullable=False)
    curatela = db.Column(db.String(100), nullable=True)
    curatela_observaciones = db.Column(db.String(100), nullable=True)
    nombre_escuela = db.Column(db.String(100), nullable=True)
    direccion_escuela = db.Column(db.String(100), nullable=True)
    grado_actual = db.Column(db.String(20), nullable=True)
    observaciones_escolares = db.Column(db.String(100), nullable=True)
    profesionales_asociados = db.Column(db.String(200), nullable=True)
    parentesco = db.Column(db.String(20), nullable=True)
    nombre_pariente = db.Column(db.String(20), nullable=True)
    apellido_pariente = db.Column(db.String(20), nullable=True)
    dni_pariente = db.Column(db.String(20), nullable=True)
    domicilio_pariente = db.Column(db.String(20), nullable=True)
    numero_celular_pariente = db.Column(db.String(20), nullable=True)
    mail_pariente = db.Column(db.String(30), nullable=True)
    nivel_escolar_alcanzado = db.Column(db.String(20), nullable=True)
    ocupacion_pariente = db.Column(db.String(50), nullable=True)
    trabajo_profesion = db.Column(db.String(50), nullable=True)
    condicion = db.Column(db.String(20), nullable=True)
    sede = db.Column(db.String(40), nullable=True)
    dias_de_trabajo = db.Column(db.String(20), nullable=True)
    profesor_terapeuta = db.Column(db.String(20), nullable=True)
    conductor_de_caballo = db.Column(db.String(20), nullable=True)
    auxiliar_de_pista = db.Column(db.String(20), nullable=True)
    #dias_de_trabajo = db.Column(db.String(20), nullable=True)
    dias_de_trabajo = db.Column(db.JSON, nullable=True)

    eliminado = db.Column(db.Boolean, default=False, nullable=False)

    @staticmethod
    def buscar_por_nombre(nombre, num_page=1, per_page=5, orden=None):
        """Filtra amazonas por nombre con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.nombre.ilike(f"%{nombre}%"))
        if orden:
            query = Amazona.ordenar_por_campo(query, 'nombre', orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_apellido(apellido, num_page=1, per_page=5, orden='asc'):
        """Filtra amazonas por apellido con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.apellido.ilike(f"%{apellido}%"))
        if orden:
            query = Amazona.ordenar_por_campo(query, 'apellido', orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_profesionales(profesionales, num_page=1, per_page=5, orden=None):
        """Filtra amazonas por profesionales asociados con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.profesionales_asociados.ilike(f"%{profesionales}%"))
        if orden:
            query = Amazona.ordenar_por_campo(query, 'profesionales', orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_dni(dni, num_page=1, per_page=5, orden=None):
        """Filtra amazonas por DNI con paginación y ordenación."""
        query = Amazona.query.filter(Amazona.dni.ilike(f"%{dni}%"))
        if orden:
            query = Amazona.ordenar_por_campo(query, 'dni', orden)
        return query.paginate(page=num_page, per_page=per_page)

    @staticmethod
    def buscar_por_tipo(tipo, valor, num_page=1, per_page=5, orden=None):
        """Filtra amazonas según el tipo con paginación y ordenación."""
        funciones_busqueda = {
            'nombre': Amazona.buscar_por_nombre,
            'apellido': Amazona.buscar_por_apellido,
            'dni': Amazona.buscar_por_dni,
            'Profesionales': Amazona.buscar_por_profesionales
        }
        buscar_func = funciones_busqueda.get(tipo)
        if buscar_func:
            return buscar_func(valor, num_page=num_page, per_page=per_page, orden=orden)
        else:
            raise ValueError(f"Tipo de búsqueda no válido. (Tipo => {tipo}, Valor => {valor})")

    @staticmethod
    def ordenar_por_campo(query, campo, orden):
        """Ordena los resultados por un campo especificado antes de paginar."""
        try:
            if orden == 'asc':
                ordered_query = query.order_by(getattr(Amazona, campo).asc())
            else:
                ordered_query = query.order_by(getattr(Amazona, campo).desc())
        except Exception as e:
            print(f"Error en la ordenación: {e}")
            raise
        return ordered_query

    edad = db.Column(db.Integer)
    fecha_nacimiento = db.Column(db.Date)
    lugar_nacimiento = db.Column(db.String(200))  # localidad y provincia
    domicilio_actual = db.Column(db.String(300))  # calle, nro, depto., localidad, provincia
    telefono_actual = db.Column(db.String(20))
    contacto_emergencia = db.Column(db.String(20))
    tel_emergencia = db.Column(db.String(20))
    
    """Relación entre cobro y amazona."""
    cobros = db.relationship("Cobro", back_populates="amazona")
    
    def __repr__(self):
        return f'<Amazona {self.nombre} {self.apellido} - DNI: {self.dni}>'


    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)


    def eliminar(self):
        self.eliminado = True