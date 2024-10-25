from datetime import datetime
from src.core.database import db

class Documento(db.Model):

    __tablename__ = 'documentos_caballos'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre_archivo = db.Column(db.String(255), nullable=True)  
    tipo_archivo = db.Column(db.String(255), nullable=True)   
    url_externa = db.Column(db.String(255), nullable=True)  
    url = db.Column(db.String(255), nullable=True)
    tipo_documento = db.Column(db.String(255), nullable=False)
    fecha_carga = db.Column(db.DateTime, default=datetime.now())  
    id_caballo = db.Column(db.Integer, db.ForeignKey('caballos.id'), nullable=False)  # Relación con el caballo
    
    caballo = db.relationship('Caballo', back_populates='documentos_caballos', lazy='joined')

   # __tablename__ = 'documentos_equino'
    
    #id = db.Column(db.Integer, primary_key=True)
   # nombre_archivo = db.Column(db.String(255), nullable=True)  # Nombre del archivo cargado
    #tipo_archivo = db.Column(db.String(50), nullable=True)   # Tipo del archivo (PDF, DOC, etc.)
   # url_externa = db.Column(db.String(255), nullable=True)  # Enlace externo (Dropbox, Drive, etc.)
   # tipo_documento = db.Column(db.String(50), nullable=False)
   # fecha_carga = db.Column(db.DateTime, default=datetime.now())  # Fecha de carga
   # id_caballo = db.Column(db.Integer, db.ForeignKey('caballos.id'), nullable=False)  # Relación con el caballo
    
   # caballo = db.relationship('Caballo', back_populates='documentos_equino', lazy='joined')

    
    def __repr__(self):
        if self.nombre_archivo:
            return f"<Documento {self.nombre_archivo} (Tipo: {self.tipo_archivo})>"
        elif self.url_externa:
            return f"<Documento externo {self.url_externa}>"
        else:
            return "<Documento sin archivo ni enlace externo>"

