from datetime import datetime
from src.core.database import db

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    alias = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(128), nullable=False)
    activo = db.Column(db.Boolean, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now())
    updated_at = db.Column(db.DateTime, default=datetime.now(), onupdate=datetime.now())
    
    def __repr__(self):
        return f"<ID={self.id}, EMAIL='{self.email}', ALIAS='{self.alias}', ACTIVO={self.activo}.>"