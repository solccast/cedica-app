from datetime import datetime
from sqlalchemy import Enum
import enum
from src.core.database import db
from src.core.equipo.miembro import Miembro

"""Enum para los medios de pago."""
class MedioDePagoEnum(enum.Enum):
    EFECTIVO = "Efectivo"
    TARJETA_CREDITO = "Tarjeta de Crédito"
    TARJETA_DEBITO = "Tarjeta de Débito"
    TRANSFERENCIA = "Transferencia"
    OTRO = "Otro"


class Cobro(db.Model):
    __tablename__ = 'cobro'
    id = db.Column(db.Integer, primary_key=True)
    fecha_pago = db.Column(db.DateTime, default=datetime.now(), nullable=False)
    medio_pago = db.Column(Enum(MedioDePagoEnum), nullable=False)
    monto = db.Column(db.Float, nullable=False)
    observaciones = db.Column(db.Text, nullable=True)

    """Clave foránea para acceder al miembro del equipo que recibe el dinero."""
    recibido_por_id = db.Column(db.Integer, db.ForeignKey('miembros.id'), nullable=False)

    """Relación entre cobro y miembre del equipo que recibe el dinero."""
    miembro = db.relationship("Miembro", back_populates="cobros")

    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())

    def __repr__(self):
        return f'<COBRO={self.id}, MONTO={self.monto}>'