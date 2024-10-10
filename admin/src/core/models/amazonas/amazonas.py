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
    # Información de becado
    # becado = db.Column(db.Boolean, default=False)
    # observaciones_becado = db.Column(db.Text)
    
    # # Certificado de Discapacidad
    # certificado_discapacidad = db.Column(db.Boolean, default=False)
    # diagnostico = db.Column(db.String(255))  # Se llena si tiene certificado
    # otro_diagnostico = db.Column(db.String(255))  # En caso de ser OTRO
    # tipo_discapacidad = db.Column(db.String(50))  # Mental, Motora, Sensorial, Visceral
    
    # # Asignaciones y pensiones
    # percibe_asignacion = db.Column(db.Boolean, default=False)
    # asignacion_tipo = db.Column(db.String(100))  # Universal, por hijo con discapacidad, ayuda escolar anual
    # pension = db.Column(db.String(50))  # Provincial, Nacional, None
    
    # # Situación previsional
    # obra_social = db.Column(db.String(100))
    # nro_afiliado = db.Column(db.String(50))
    # curatela = db.Column(db.Boolean, default=False)
    # observaciones_previsional = db.Column(db.Text)
    
    # # Institución escolar
    # institucion_nombre = db.Column(db.String(150))
    # institucion_direccion = db.Column(db.String(250))
    # institucion_telefono = db.Column(db.String(20))
    # institucion_grado = db.Column(db.String(50))
    # institucion_observaciones = db.Column(db.Text)
    
    # # Profesionales que lo atienden
    # profesionales = db.Column(db.Text)
    
    # # Datos de familiares/tutores responsables (se puede ampliar a más responsables si es necesario)
    # parentesco1 = db.Column(db.String(50))
    # nombre_familiar1 = db.Column(db.String(100))
    # apellido_familiar1 = db.Column(db.String(100))
    # dni_familiar1 = db.Column(db.String(20))
    # domicilio_familiar1 = db.Column(db.String(300))
    # celular_familiar1 = db.Column(db.String(20))
    # email_familiar1 = db.Column(db.String(100))
    # escolaridad_familiar1 = db.Column(db.String(50))  # Primario, Secundario, Terciario, Universitario
    # ocupacion_familiar1 = db.Column(db.String(100))
    
    # parentesco2 = db.Column(db.String(50))
    # nombre_familiar2 = db.Column(db.String(100))
    # apellido_familiar2 = db.Column(db.String(100))
    # dni_familiar2 = db.Column(db.String(20))
    # domicilio_familiar2 = db.Column(db.String(300))
    # celular_familiar2 = db.Column(db.String(20))
    # email_familiar2 = db.Column(db.String(100))
    # escolaridad_familiar2 = db.Column(db.String(50))
    # ocupacion_familiar2 = db.Column(db.String(100))
    
    # # Trabajo en la institución
    # propuesta_trabajo = db.Column(db.String(50))  # Hipoterapia, Monta Terapéutica, etc.
    # condicion_trabajo = db.Column(db.String(50))  # REGULAR, DE BAJA
    # sede = db.Column(db.String(50))  # CASJ, HLP, OTRO
    # dias = db.Column(db.String(100))  # Lunes, Martes, etc. (almacenar como string de días seleccionados)
    # profesor = db.Column(db.String(100))  # Profesor/a o terapeuta
    # conductor_caballo = db.Column(db.String(100))  # Conductor/a del caballo
    # caballo = db.Column(db.String(100))  # Nombre del caballo
    # auxiliar_pista = db.Column(db.String(100))  # Auxiliar de pista
    
    


