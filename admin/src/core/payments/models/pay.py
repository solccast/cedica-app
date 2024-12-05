import enum
from datetime import datetime
from sqlalchemy import Enum
from src.core.database import db

class TipoPago(enum.Enum):
    HONORARIOS = "Honorarios",
    PROVEEDOR = "Proveedor",
    GASTOS_VARIOS = "Gastos varios",


class Pago(db.Model):
    __tablename__ = "pago"
    id = db.Column(db.Integer, primary_key=True)
    monto = db.Column(db.Float, nullable=False)
    fecha_pago = db.Column(db.Date, nullable=False)
    tipo_pago = db.Column(Enum(TipoPago), nullable=False) #honorarios 
    descripcion = db.Column(db.String(255), nullable=True)  
    
    """Timestamps para llevar registro de cuándo se creó y se actualizó el registro."""
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())

    beneficiario_id = db.Column(db.Integer, db.ForeignKey('miembros.id'), nullable=True)    
    beneficiario = db.relationship('Miembro', backref='pagos')

    def __repr__(self):
        return (f"<ID={self.id}, BENEFICIARIO={self.beneficiario}, MONTO={self.monto}, "
                f"FECHA_PAGO={self.fecha_pago}, TIPO_PAGO={self.tipo_pago}>")