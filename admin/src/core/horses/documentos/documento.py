from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from src.core.database import db

class Documento(db.Model):
    __tablename__ = 'documentos'
    
    id = Column(Integer, primary_key=True)
    nombre_archivo = Column(String(255), nullable=True)  # Nombre del archivo cargado
    tipo_archivo = Column(String(50), nullable=True)   # Tipo del archivo (PDF, DOC, etc.)
    url_externa = Column(String(255), nullable=True)  # Enlace externo (Dropbox, Drive, etc.)
    tipo_documento = Column(String(50), nullable=False)
    fecha_carga = Column(DateTime, default=datetime.utcnow)  # Fecha de carga
    id_caballo = Column(Integer, ForeignKey('caballos.id'), nullable=False)  # Relación con el caballo
    
    caballo = relationship('Caballo', back_populates='documentos', lazy='joined')
    
    def __repr__(self):
        if self.nombre_archivo:
            return f"<Documento {self.nombre_archivo} (Tipo: {self.tipo_archivo})>"
        elif self.url_externa:
            return f"<Documento externo {self.url_externa}>"
        else:
            return "<Documento sin archivo ni enlace externo>"

