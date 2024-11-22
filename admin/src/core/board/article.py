from src.core.database import db
from datetime import datetime 

class Article(db.Model):
    __tablename__ = 'articles'
    id = db.Column(db.Integer, primary_key=True)
    published_at = db.Column(db.DateTime, nullable=True)
    created = db.Column(db.DateTime, default=lambda: datetime.now())
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(), onupdate=datetime.now())
    title = db.Column(db.String(100), nullable=False)
    summary = db.Column(db.String(300), nullable=False)
    content = db.Column(db.String(500), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Borrador")