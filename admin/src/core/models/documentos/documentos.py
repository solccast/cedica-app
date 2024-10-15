import enum
from src.core.database import db
from datetime import timezone, datetime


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
    enlace = db.Column(db.Boolean, nullable=True)
    fecha_subida = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))  # Campo de fecha
    amazon_id = db.Column(db.Integer, db.ForeignKey('amazonas.id'), nullable=False)  # Llave foránea
    def __repr__(self):
        return f'<Documents {self.titulo} {self.tipo} - es enlace: {self.es_enlace}>'

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def eliminar(self):
        self.eliminado = True
