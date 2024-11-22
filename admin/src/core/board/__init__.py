from src.core.board.article import Article
from src.core.board.message import Message
from src.core.database import db
from sqlalchemy import and_
from datetime import datetime
from flask import jsonify

def create_message(**kwargs):
    """Lista todos los articulos"""
    mssg = Message(**kwargs)
    db.session.add(mssg)
    db.session.commit()
    return mssg


def list_messages(num_page=1, per_page=10):
    """Lista todos los mensajes"""
    return Message.query.paginate(page=num_page, per_page=per_page)


def create_article(**kwargs):
    """Crear Articulo"""
    art = Article(**kwargs)
    db.session.add(art)
    db.session.commit()
    return art


def list_articles(author=None, published_from=None, published_to=None, page=1, per_page=10):
    """Aplica filtros a la consulta de artículos y devuelve un objeto paginado."""
    query = Article.query

    """Filtrar por estado 'publicado'."""
    query = query.filter(Article.status.ilike("publicado"))

    """Filtro por autor."""
    if author:
        query = query.filter(Article.author.ilike(f"%{author}%"))

    """Filtro por fecha de publicación (desde)."""
    if published_from:
        try:
            published_from_obj = datetime.fromisoformat(published_from)
            query = query.filter(Article.published_at >= published_from_obj)
        except ValueError:
            raise ValueError("Formato de fecha inválido para published_from.")

    """Filtro por fecha de publicación (hasta)."""
    if published_to:
        try:
            published_to_obj = datetime.fromisoformat(published_to)
            query = query.filter(Article.published_at <= published_to_obj)
        except ValueError:
            raise ValueError("Formato de fecha inválido para published_to.")

    """Ordenar por fecha de creación (las más recientes primero)."""
    query = query.order_by(Article.created.desc())

    """Paginación."""
    return query.paginate(page=page, per_page=per_page, error_out=False)


def find_article_by_id(id):
    """Metodo que obtiene un articulo por su id"""
    return Article.query.get_or_404(id)


def update_article(**kwargs):
    """Metodo que actualiza un articulo"""
    article = find_article_by_id(kwargs.get("id"))
    if article is None:
        return None

    article.update(**kwargs)
    db.session.commit()

    return article


def delete_article(id):
    """Metodo que elimina un articulo"""
    article = find_article_by_id(id)
    if article:
        article.eliminar()
    return article


def buscar_por_estado(estado, num_page=1, per_page=5):
    """Filtra amazonas por nombre con paginación y ordenación."""
    query = Article.query.filter(Article.state.ilike(f"%{estado}%"))
    return query.paginate(page=num_page, per_page=per_page)