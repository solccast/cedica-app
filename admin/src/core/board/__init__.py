from src.core.board.article import Article
from src.core.board.message import Message
from src.core.database import db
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


def list_articles(author, start_date, end_date, num_page, page):
    """Lista todos los artículos"""

    # Si faltan parámetros, devolver todos los artículos paginados
    if not all([start_date, end_date]):
        paginated_articles = Article.query.paginate(page=num_page, per_page=page, error_out=False)
        
        results = [{
            'id': article.id,
            'author': article.author,
            'created': article.created.strftime('%Y-%m-%d %H:%M:%S')
        } for article in paginated_articles.items]

        return jsonify({
            'total': paginated_articles.total,
            'pages': paginated_articles.pages,
            'current_page': paginated_articles.page,
            'per_page': paginated_articles.per_page,
            'data': results
        })

    # Filtra si se envían todos los parámetros requeridos
    query = Article.query
    if author:
        query = query.filter(Article.author.ilike(f"%{author}%"))
    if start_date:
        try:
            start_date_obj = datetime.strptime(start_date, '%Y-%m-%d')
            query = query.filter(Article.created >= start_date_obj)
        except ValueError:
            return jsonify({'error': 'Formato de fecha inválido para start_date. Use YYYY-MM-DD.'}), 400

    if end_date:
        try:
            end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
            query = query.filter(Article.created <= end_date_obj)
        except ValueError:
            return jsonify({'error': 'Formato de fecha inválido para end_date. Use YYYY-MM-DD.'}), 400

    # Paginación
    paginated_articles = query.paginate(page=num_page, per_page=page, error_out=False)
    
    # Formatear respuesta
    results = [{
        'id': article.id,
        'author': article.author,
        'created': article.created.strftime('%Y-%m-%d %H:%M:%S')
    } for article in paginated_articles.items]

    return jsonify({
        'total': paginated_articles.total,
        'pages': paginated_articles.pages,
        'current_page': paginated_articles.page,
        'per_page': paginated_articles.per_page,
        'data': results
    })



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