from datetime import datetime
from src.core.database import db

class Caballo(db.Model):
    __tablename__ = "caballos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=True)
    genero = db.Column(db.String(20), nullable=False)
    raza = db.Column(db.String(100), nullable=True)
    pelaje = db.Column(db.String(50), nullable=True)
    tipo_adquisicion = db.Column(db.String(20), nullable=False)
    fecha_ingreso = db.Column(db.Date, nullable=False)
    ubicacion_asignada = db.Column(db.String(100), nullable=True)
    entrenadores = db.Column(db.ARRAY(db.String), nullable=True)
    actividad_asignada = db.Column(db.String(50), nullable=False)
    creado_en = db.Column(db.DateTime, default=datetime.now)
    actualizado_en = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    # Relación con documentos
    documentos_caballos = db.relationship('Documento', back_populates='caballo', cascade='all, delete', lazy='dynamic')
    #documentos_equino = db.relationship('Documento', back_populates='caballo', cascade='all, delete', lazy='dynamic')
    # Relación con amazonas
    amazonas = db.relationship('Amazona', back_populates='caballo', lazy='dynamic')


    def __repr__(self):
        return f"<Caballo {self.nombre}>"
    

    def get_by_horse():
        caballo_id = request.form.get("horse")  # ID del caballo seleccionado
        
        # Validar y buscar el caballo en la base de datos
        caballo = None
        if caballo_id:
            caballo = Caballo.query.get(caballo_id)
            if not caballo:
                raise ValueError("El caballo seleccionado no existe.")
    