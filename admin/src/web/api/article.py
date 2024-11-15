from flask import Blueprint, request, jsonify, Response
from src.core.board import list_articles, create_article
from src.web.schemas.article import article_schema, articles_schema, create_article_schema

bp_articles = Blueprint("api", __name__, url_prefix="/api/consultas")


@bp_articles.get('/')
def index():
    articles = list_articles()
    data = articles_schema.dumps(articles)
    return jsonify(data), 200


@bp_articles.post('/')
def create():
    attrs = request.get_json()
    errors = create_article_schema.validate(attrs)

    if errors:
        return jsonify(errors), 400
    else:
        kwargs = create_article_schema.load(attrs)
        new_article = create_article(**kwargs)
        data = article_schema.dump(new_article)
        return jsonify(data), 201