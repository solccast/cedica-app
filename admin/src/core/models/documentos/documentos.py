from src.core.database import db
from flask_sqlalchemy import SQLAlchemy
from datetime import timezone, datetime

class Document(db.Model):
    __tablename__ = 'documentos'
    
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(100), nullable=False)
    enlace = db.Column(db.Boolean, nullable=True)
    fecha_subida = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))  # Campo de fecha
    
    def __repr__(self):
        return f'<Documents {self.titulo} {self.tipo} - es enlace: {self.es_enlace}>'

    def update(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)

    def eliminar(self):
        self.eliminado = True
