from flask import session
from src.core.board.article import Article
from src.core.database import db
from src.core import constants
from datetime import datetime


def create_article(**kwargs):
    """Crear Articulo"""
    art = Article(**kwargs)
    if art.status == 'Publicado':
        art.published_at = datetime.now()

    db.session.add(art)
    db.session.commit()
    return art


def list_articles(author=None, page=1, per_page=constants.PER_PAGE, status=None, sort_by="asc"):
    """Aplica filtros a la consulta de artículos y devuelve un objeto paginado."""
    query = Article.query

    """Aplicación de filtros por estado"""
    if status:
        query = query.filter(Article.status == status)

    """Filtro por autor."""
    if author:
        query = query.filter(Article.author.ilike(f"%{author}%"))

    """Ordenar por fecha de creación (las más recientes primero)."""
    if sort_by == "asc":
        query = query.order_by(Article.created.asc())
    else:
        query = query.order_by(Article.created.desc())

    """Paginación."""
    return query.paginate(page=page, per_page=per_page, error_out=False)


def find_article_by_id(id):
    """Metodo que obtiene un articulo por su id"""
    return Article.query.get_or_404(id)


def update_article(article, **kwargs):
    """Metodo que actualiza un articulo"""

    article.update(**kwargs)
    db.session.commit()

    return article


def delete_article(article):
    """Metodo que elimina un articulo"""

    db.session.delete(article)
    db.session.commit()


def buscar_por_estado(estado, num_page=1, per_page=constants.PER_PAGE):
    """Filtra amazonas por nombre con paginación y ordenación."""
    query = Article.query.filter(Article.state.ilike(f"%{estado}%"))
    return query.paginate(page=num_page, per_page=per_page, error_out=False)