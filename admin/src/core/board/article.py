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
    status = db.Column(db.String(20), nullable=False)

    def __repr__(self): 
        return f'<Article {self.id}>'
    

    def update(self, **kwargs):
        """
        Actualización de los atributos del artículo.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)  
        
        if self.status == 'Publicado':
            self.published_at = datetime.now()
        
        self.updated_at = datetime.now()    

    def estados():
        """
        Retorna los estados posibles de un artículo.
        """
        return ['Publicado', 'Borrador', 'Archivado']