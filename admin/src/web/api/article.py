from src.web.helpers.messages import get_schema_400
from flask import Blueprint, request, jsonify
from src.core.board import list_articles, create_article
from src.web.schemas.article import article_schema, create_article_schema

bp_articles = Blueprint("articles", __name__, url_prefix="/articles")


@bp_articles.get('/')
def index():
    # Obtener parámetros de búsqueda
    author = request.args.get('author', None)
    start_date = request.args.get('start_date', None)
    end_date = request.args.get('end_date', None)
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    required_params = [page, per_page, author]  # Define los obligatorios
    if not all(required_params):
        return jsonify({"error":"Parámetros inválidos o faltantes en la solicitud."}), 400
    articles = list_articles(author=author, start_date=start_date, end_date=end_date, num_page=page, page=per_page), 200
    return articles, 200

@bp_articles.post('/')
def create():
    attrs = request.get_json()
    errors = create_article_schema.validate(attrs)

    if errors:
        return get_schema_400(), 400
    else:
        kwargs = create_article_schema.load(attrs)
        new_article = create_article(**kwargs)
        data = article_schema.dump(new_article)
        return jsonify(data), 201