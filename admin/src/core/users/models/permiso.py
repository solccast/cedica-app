from datetime import datetime
from src.core.database import db
from src.core.users.models.rol_permiso import rol_permiso

class Permiso(db.Model):
    __tablename__ = "permiso"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), unique=True, nullable=False)    
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())
    
    """Relación entre rol y permiso."""
    roles = db.relationship("Rol", secondary=rol_permiso, back_populates="permisos")

    def __repr__(self):
        return (f"<ID={self.id}, NOMBRE={self.nombre}>")