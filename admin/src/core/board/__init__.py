from src.core.board.article import Article
from src.core.database import db
from src.core import constants


def create_article(**kwargs):
    """Crear Articulo"""
    art = Article(**kwargs)
    db.session.add(art)
    db.session.commit()
    return art


def list_articles(num_page=1, per_page=constants.PER_PAGE):
    """Lista todos los articulos"""
    return Article.query.paginate(page=num_page, per_page=per_page)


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


def buscar_por_estado(estado, num_page=1, per_page=constants.PER_PAGE):
    """Filtra amazonas por nombre con paginación y ordenación."""
    query = article.query.filter(Article.state.ilike(f"%{estado}%"))
    return query.paginate(page=num_page, per_page=per_page)