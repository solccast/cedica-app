import enum
from src.core.database import db
from datetime import date


class Propuesta_Institucional(enum.Enum):
    HIPOTERAPIA = 'Hipoterapia'
    MONTA_TERAPEUTICA = 'Monta Terapéutica'
    DEPORTE_ECUESTRE_ADAPTADO = 'Deporte Ecuestre Adaptado'
    ACTIVIDADES_RECREATIVAS = 'Actividades Recreativas'
    EQUITACION = 'Equitación'

    @classmethod
    def valores(cls):
        return [item.value for item in cls]


class Amazona(db.Model):
    __tablename__ = 'amazonas'
    id = db.Column(db.Integer, primary_key=True)
    # Datos personales
    nombre = db.Column(db.String(100), nullable=False)
    apellido = db.Column(db.String(100), nullable=False)
    dni = db.Column(db.String(200), unique=True, nullable=False)
    edad = db.Column(db.Integer(), nullable=False)
    provincia_nacimiento = db.Column(db.String(200), nullable=False)
    localidad_nacimiento = db.Column(db.String(200), nullable=False)
    numero_personal = db.Column(db.String(200), nullable=False)
    numero_de_emergencia = db.Column(db.String(200))
    calle_dir = db.Column(db.String(200))
    codigo_postal = db.Column(db.String(10), nullable=True)
    nro_casa_dir = db.Column(db.String(10), nullable=True)
    nro_dpto = db.Column(db.String(10), nullable=True)
    provincia_actual = db.Column(db.String(200), nullable=False)
    localidad_actual = db.Column(db.String(200), nullable=False)
    posee_beca = db.Column(db.Boolean, nullable=False)
    beca_observaciones = db.Column(db.String(200), nullable=True)
    porcentaje_beca = db.Column(db.String(3), nullable=True)
    certificado_discapacidad = db.Column(db.Boolean, nullable=False)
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
    nro_afiliado = db.Column(db.String(20), nullable=True)
    curatela = db.Column(db.String(100), nullable=True)
    curatela_observaciones = db.Column(db.String(100), nullable=True)
    nombre_escuela = db.Column(db.String(100), nullable=True)
    direccion_escuela = db.Column(db.String(100), nullable=True)
    telefono_escuela = db.Column(db.String(100), nullable=True)
    grado_actual = db.Column(db.String(100), nullable=True)
    observaciones_escolares = db.Column(db.String(100), nullable=True)
    profesionales_asociados = db.Column(db.String(200), nullable=True)
    parentesco = db.Column(db.String(100), nullable=True)
    nombre_pariente = db.Column(db.String(100), nullable=True)
    apellido_pariente = db.Column(db.String(100), nullable=True)
    dni_pariente = db.Column(db.String(10), nullable=True)
    domicilio_pariente = db.Column(db.String(200), nullable=True)
    numero_celular_pariente = db.Column(db.String(200), nullable=True)
    mail_pariente = db.Column(db.String(30), nullable=True)
    nivel_escolar_alcanzado = db.Column(db.String(200), nullable=True)
    ocupacion_pariente = db.Column(db.String(50), nullable=True)
    trabajo_profesion = db.Column(db.String(50), nullable=False)
    condicion = db.Column(db.String(200), nullable=True)
    sede = db.Column(db.String(40), nullable=True)
    dias_de_trabajo = db.Column(db.JSON, nullable=True)
    documentos = db.relationship('Document', backref='amazona', lazy=True, cascade='all, delete-orphan')
    tiene_deuda = db.Column(db.Boolean, default=False, nullable=False)
    # Relación entre cobro y amazona
    cobros = db.relationship("Cobro", back_populates="amazona", cascade="save-update, merge", passive_deletes=True) # Evita eliminación en cascada
    # Relación entre amazona y caballo
    caballo_id = db.Column(db.Integer, db.ForeignKey('caballos.id'), nullable=True)
    caballo = db.relationship('Caballo', back_populates='amazonas')
    # Relación con Profesionales
    profesor_terapeuta_id = db.Column(db.Integer, db.ForeignKey('miembros.id'), nullable=True)
    profesor_terapeuta = db.relationship('Miembro', foreign_keys=[profesor_terapeuta_id], backref='amazonas_como_profesor')
    conductor_caballo_id = db.Column(db.Integer, db.ForeignKey('miembros.id'), nullable=True)
    conductor_caballo = db.relationship('Miembro', foreign_keys=[conductor_caballo_id], backref='amazonas_como_conductor')
    auxiliar_pista_id = db.Column(db.Integer, db.ForeignKey('miembros.id'), nullable=True)
    auxiliar_pista = db.relationship('Miembro', foreign_keys=[auxiliar_pista_id], backref='amazonas_como_auxiliar')


    def __repr__(self):
        return f'<Amazona {self.nombre} {self.apellido} - DNI: {self.dni}>'


    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)


    def eliminar(self):
        db.session.delete(self)
        db.session.commit()