import enum
from src.core.database import db
from datetime import timezone, datetime

"""Enum para los tipos de documentos."""
class Tipos_Documentos(enum.Enum):
    ENTREVISTA = "Entrevista"
    EVALUACION = "Evaluación"
    PLANIFICACIONES = "Planificaciones"
    EVOLUACION = "Evolución"
    CRONICA = "Crónicas"
    DOCUMENTAL = "Documental"


    @classmethod
    def valores(cls):
        return [item.value for item in cls]


class Extensions(enum.Enum):
    PDF = 'pdf'
    DOC = 'doc'
    DOCX = 'docx'
    XLS = 'xls'
    XLSX = 'xlsx'
    JPEG = 'jpeg'
    JPG = 'jpg'

    @classmethod
    def valores(cls):
        return [item.value for item in cls]


class Document(db.Model):
    __tablename__ = 'documentos'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(100), nullable=False)
    es_enlace = db.Column(db.Boolean, nullable=False)   
    fecha_subida = db.Column(db .DateTime, default=lambda: datetime.now(timezone.utc))
    amazona_id = db.Column(db.Integer, db.ForeignKey('amazonas.id'), nullable=False)
    path_to_doc = db.Column(db.String(300), nullable=True)


    def __repr__(self):
        return f'<Documents {self.titulo} {self.tipo} - es enlace: {self.es_enlace}>'


    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)


    def eliminar(self):
        db.session.delete(self)
        db.session.commit()