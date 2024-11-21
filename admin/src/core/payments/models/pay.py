from datetime import datetime
from src.core.database import db

class Pago(db.Model):
    __tablename__ = "pago"
    id = db.Column(db.Integer, primary_key=True)
    beneficiario = db.Column(db.String(120), nullable=False) #miembros
    monto = db.Column(db.Float, nullable=False)
    fecha_pago = db.Column(db.Date, nullable=False)
    tipo_pago = db.Column(db.String(50), nullable=False) #honorarios 
    descripcion = db.Column(db.String(255), nullable=True)  
    
    """Timestamps para llevar registro de cuándo se creó y se actualizó el registro."""
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())
    
    def __repr__(self):
        return (f"<ID={self.id}, BENEFICIARIO={self.beneficiario}, MONTO={self.monto}, "
                f"FECHA_PAGO={self.fecha_pago}, TIPO_PAGO={self.tipo_pago}>")