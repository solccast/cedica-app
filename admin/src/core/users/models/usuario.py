from datetime import datetime
from src.core.database import db
from src.core.users.models.rol import Rol;

class Usuario(db.Model):
    __tablename__ = "usuario"
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    alias = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(256), nullable=False)
    activo = db.Column(db.Boolean, nullable=False)
    bloqueado = db.Column(db.Boolean, default=False)
    system_admin = db.Column(db.Boolean, default=False)

    """Clave foránea para acceder al rol."""
    rol_id = db.Column(db.Integer, db.ForeignKey("rol.id"), nullable=True)

    """Relación entre usuario y rol."""
    rol = db.relationship("Rol", back_populates="usuarios")

    """Relación entre cobro y usuario que recibe el dinero."""
    cobros = db.relationship("Cobro", back_populates="usuario")
    
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())
    
    def __repr__(self):
        return (f"<ID={self.id}, EMAIL={self.email}, ALIAS={self.alias}, "
                f"ACTIVO={self.activo}, BLOQUEADO={self.bloqueado}, "
                f"SYSTEM_ADMIN={self.system_admin}>")