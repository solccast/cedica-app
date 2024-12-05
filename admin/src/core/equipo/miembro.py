import enum
from src.core.database import db
from datetime import datetime

class Profesion(enum.Enum):
    PSICOLOGO = 'Psicologo/a'
    PSICOMOTRICISTA = 'Psicomotricista'
    MEDICO = 'Medico/a'
    KINESIOLOGO = 'Kinesiologo/a'
    TERAPISTA_OCUPACIONAL = 'Terapista Ocupacional'
    PSICOPEDAGOGO = 'Psicopedagogo/a'
    DOCENTE = 'Docente'
    PROFESOR = 'Profesor/a'
    FONOAUDIOLOGO = 'Fonoaudiologo/a'
    VETERINARIO = 'Veterinario/a'
    OTRO = 'Otro'

    @classmethod
    def valores(cls):
        """
        Retorna los valores de la enumeración Profesion en una lista.
        """
        return [item.value for item in cls]


class PuestoLaboral(enum.Enum):
    ADMINISTRATIVO = "Administrativo/a"
    TERAPEUTA = "Terapeuta"
    CONDUCTOR = "Conductor/a"
    AUXILIAR_DE_PISTA = "Auxiliar de Pista"
    HERRERO = "Herrero/a"
    VETERINARIO = "Veterinario/a"
    ENTRENADOR_DE_CABALLOS = "Entrenador de Caballos"
    DOMADOR = "Domador/a"
    PROFESOR_DE_EQUITACION = "Profesor de Equitacion"
    DOCENTE_DE_CAPACITACION = "Docente de Capacitación"
    AUXILIAR_DE_MANTEMIENTO = "Auxiliar de Mantenimiento"
    OTRO = "Otro"

    @classmethod
    def valores(cls):
        """
        Retorna los valores de la enumeración PuestoLaboral en una lista.
        """
        return [item.value for item in cls]


class Condicion(enum.Enum):
    VOLUNTARIO = "Voluntario/a"
    PERSONAL_RENTADO = "Personal Rentado"

    @classmethod
    def valores(cls):
        """
        Retorna los valores de la enumeración Condicion en una lista.
        """
        return [item.value for item in cls]


class Miembro(db.Model): 
    __tablename__ = "miembros"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(120), nullable=False)
    apellido = db.Column(db.String(120), nullable=False)
    dni = db.Column(db.String(10), nullable=False, unique=True)
    email = db.Column(db.String(255), nullable=False)
    domicilio = db.Column(db.String(255), nullable=False)
    localidad = db.Column(db.String(120), nullable=False)
    telefono = db.Column(db.String(50), nullable=False)
    fecha_inicio = db.Column(db.DateTime, nullable=False)
    fecha_cese = db.Column(db.DateTime, nullable=True)
    nombre_contacto_emergencia = db.Column(db.String(120), nullable=True)
    telefono_contacto_emergencia = db.Column(db.String(50), nullable=True)
    profesion = db.Column(db.Enum(Profesion), nullable=False) 
    puesto_laboral = db.Column(db.Enum(PuestoLaboral), nullable=False)  
    obra_social = db.Column(db.String(120), nullable=True)
    nro_afiliado = db.Column(db.Integer, nullable=True)
    condicion = db.Column(db.Enum(Condicion), nullable=False)
    activo = db.Column(db.Boolean, nullable=False)
    usuario_id = db.Column("Usuario", db.Integer, db.ForeignKey('usuario.id'), nullable=True)
    usuario = db.relationship("Usuario", backref="miembros")

    # Campos para almacenar las URLs de los documentos
    titulo_url = db.Column(db.String(255), nullable=True)
    copia_dni_url = db.Column(db.String(255), nullable=True)
    cv_actualizado_url = db.Column(db.String(255), nullable=True)
    
    """Relación entre cobro y miembro que recibe el dinero."""
    cobros = db.relationship("Cobro", back_populates="miembro", cascade="all, delete-orphan")

    created_at = db.Column(db.DateTime, default=datetime.now())
    
    def __repr__(self):
        """ 
        Representación de la clase Miembro en forma de string.
        """
        return f"<#{self.id}, nombre= {self.nombre}, apellido= {self.apellido}, puesto laboral= {self.puesto_laboral}>"
    
    def update(self, **kwargs):
        """
        Actualización de los atributos del miembro.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)

    def asociar_usuario(self, usuario_id):
        """
        Asociación de un usuario a un miembro.
        """
        self.usuario_id = usuario_id
    
    def desasociar_usuario(self):
        """
        Desasociación de un usuario a un miembro.
        """
        self.usuario_id = None

    def activar_desactivar(self):
        """
        Activa o desactiva un miembro.
        """
        self.activo = not self.activo