import enum
from datetime import datetime
from src.core.database import db

class EstadoConsulta(enum.Enum):
    PENDIENTE = "Pendiente"
    EN_PROCESO = "En Proceso"
    FINALIZADA = "Finalizada"

    @classmethod
    def valores(cls):
        """
        Retorna los valores de la enumeración EstadoConsulta en una lista.
        """
        return [item.value for item in cls]
    
    @classmethod
    def transiciones_validas(cls):
        """
        Retorna un diccionario con las transiciones válidas desde cada estado.
        """
        return {
            cls.PENDIENTE: [cls.EN_PROCESO],
            cls.EN_PROCESO: [cls.FINALIZADA],
            cls.FINALIZADA: [],  # No hay transiciones válidas desde FINALIZADA
        }


class Consulta(db.Model):
    __tablename__ = "consultas"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=True)
    email = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum(EstadoConsulta), nullable=False, default=EstadoConsulta.PENDIENTE)
    comment = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now)
    closed_at = db.Column(db.DateTime, nullable=True)

    def __repr__(self):
        return f"<Consulta {self.nombre_completo} - {self.estado}>"

    def to_dict(self):
        """Retorna diccionario con los atributos de dicho objeto"""
        return {
            "id": self.id,
            "nombre_completo": self.nombre_completo,
            "email": self.email,
            "mensaje": self.mensaje,
            "estado": self.estado.value,
            "comentario": self.comentario,
            "creado_en": self.creado_en.isoformat(),
            "actualizado_en": self.actualizado_en.isoformat() if self.actualizado_en else None
        }
    
    def update(self, **kwargs):
        """
        Actualización de los atributos del miembro.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)  
        
        if self.status == EstadoConsulta.FINALIZADA:
            self.closed_at = datetime.now()
        else: 
            self.closed_at = None
          
        self.updated_at = datetime.now()