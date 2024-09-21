from datetime import datetime
from src.core.database import db

class Permiso(db.Model):
    __tablename__ = "permiso"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), unique=True, nullable=False)

    """Relación entre rol y permiso."""
    roles = db.relationship("Rol", back_populates="permisos")
    
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())
    
    def __repr__(self):
        return (f"<ID={self.id}, NOMBRE={self.nombre}>")