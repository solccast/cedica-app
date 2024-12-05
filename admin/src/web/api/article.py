from src.web.helpers.messages import get_schema_400
from flask import Blueprint, request, jsonify
from src.core import constants
from src.core.board import list_articles, create_article
from src.web.schemas.article import article_schema, create_article_schema, update_article_schema
from src.core.board import (
    list_articles,
    create_article,
    find_article_by_id,
    update_article,
    delete_article
)

bp_articles = Blueprint("articles", __name__, url_prefix="/articles")

@bp_articles.get('/')
def index():
    """Retorna una lista con los articulos creados o filtrados."""
    author = request.args.get('author', type=str)
    published_from = request.args.get('published_from', type=str)
    published_to = request.args.get('published_to', type=str)
    page = request.args.get('page', default=1, type=int)
    per_page = request.args.get('per_page', default=constants.PER_PAGE, type=int)

    """Aplicar filtros y obtener los artículos."""
    try:
        articles = list_articles(
            author=author,
            published_from=published_from,
            published_to=published_to,
            page=page,
            per_page=per_page,
            status='Publicado'
        )
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    """Serializar datos con marshmallow."""
    data = article_schema.dump(articles.items, many=True)
    response = {
        'data': data,
        'page': articles.page,
        'per_page': articles.per_page,
        'total': articles.total
    }
    return jsonify(response), 200


@bp_articles.post('/')
def create():
    """Procesa la solicitud de un posible articulo y retorna la respuesta si lo crea o hay un error"""
    attrs = request.get_json()
    errors = create_article_schema.validate(attrs)

    if errors:
        return get_schema_400(), 400
    else:
        kwargs = create_article_schema.load(attrs)
        new_article = create_article(**kwargs)
        data = article_schema.dump(new_article)
        return jsonify(data), 201
    
@bp_articles.get('/<int:id>')
def show(id):
    """Muestra un artículo específico por ID."""
    try:
        article = find_article_by_id(id)
    except ValueError as e:
        return jsonify({'error': str(e)}), 404

    return jsonify(article_schema.dump(article)), 200


@bp_articles.put('/<int:id>')
def update(id):
    """Actualiza un artículo específico por ID."""
    attrs = request.get_json()
    errors = update_article_schema.validate(attrs)

    if errors:
        return get_schema_400(), 400

    kwargs = update_article_schema.load(attrs)
    try:
        updated_article = update_article(id, kwargs)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    return jsonify(article_schema.dump(updated_article)), 200


@bp_articles.delete('/<int:id>')
def destroy(id):
    """Elimina un artículo específico por ID."""
    try:
        delete_article(id)
    except ValueError as e:
        return jsonify({'error': str(e)}), 404

    return '', 204    