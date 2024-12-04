from datetime import datetime
from src.core.database import db
from src.core.users.models.rol_permiso import rol_permiso

class Rol(db.Model):
    __tablename__ = "rol"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), unique=True, nullable=False)
    is_admin = db.Column(db.Boolean, default=False, nullable=False)

    """Relación entre usuario y rol."""
    usuarios = db.relationship("Usuario", back_populates="rol")

    """Relación entre rol y permiso."""
    permisos = db.relationship("Permiso", secondary=rol_permiso, back_populates="roles")
    
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())
    
    def __repr__(self):
        return (f"<ID={self.id}, NOMBRE={self.nombre}>")