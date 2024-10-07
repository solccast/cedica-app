from datetime import datetime
from sqlalchemy import Enum
import enum
from src.core.database import db
from src.core.users.models.usuario import Usuario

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
    esta_al_dia = db.Column(db.Boolean, nullable=False, default=True)

    """Clave foránea para acceder al usuario que recibe el dinero."""
    recibido_por_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

    """Relación entre cobro y usuario que recibe el dinero."""
    usuario = db.relationship("Usuario", back_populates="cobros")

    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())

    def __repr__(self):
        return f'<COBRO={self.id}, MONTO={self.monto}>'