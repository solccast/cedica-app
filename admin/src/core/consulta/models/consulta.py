from datetime import datetime
from src.core.database import db

class Consulta(db.Model):
    __tablename__ = "consultas"
    id = db.Column(db.Integer, primary_key=True)
    nombre_completo = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    mensaje = db.Column(db.Text, nullable=False)
    estado = db.Column(db.String(50), nullable=False, default="Pendiente")
    comentario = db.Column(db.Text, nullable=True)
    creado_en = db.Column(db.DateTime, default=datetime.now)
    actualizado_en = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)

    def __repr__(self):
        return f"<Consulta {self.nombre_completo} - {self.estado}>"

    def to_dict(self):
        return {
            "id": self.id,
            "nombre_completo": self.nombre_completo,
            "email": self.email,
            "mensaje": self.mensaje,
            "estado": self.estado,
            "comentario": self.comentario,
            "creado_en": self.creado_en.isoformat(),
            "actualizado_en": self.actualizado_en.isoformat() if self.actualizado_en else None
        }