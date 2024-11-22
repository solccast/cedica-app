from src.core.database import db
from datetime import datetime 

class Message(db.Model):
    __tablename__ = 'messages'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(300), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="created")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now())
    closed_at = db.Column(db.DateTime, nullable=True)
    