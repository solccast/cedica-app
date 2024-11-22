from marshmallow import Schema, fields
from marshmallow.validate import Length, OneOf
from datetime import datetime

class ArticleSchema(Schema):
    """Esquema que representa artículos para procesar con marshmellow.""" 

    id = fields.Int(dump_only=True)
    published_at = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    created = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    updated_at = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    title = fields.Str(required=True, validate=Length(max=100))
    summary = fields.Str(validate=Length(max=300))
    content = fields.Str(required=True, validate=Length(max=500))
    author = fields.Str(required=True, validate=Length(max=100))
    status = fields.Str(missing="Borrador",validate=OneOf(["Borrador", "Publicado", "Archivado"]))


article_schema = ArticleSchema()
simple_article_schema = ArticleSchema(only=("published_at", "title", "summary"))
articles_schema = ArticleSchema(many=True)
create_article_schema = ArticleSchema(only=("title", "summary", "content", "published_at", "updated_at", "author", "status"))
update_article_schema = ArticleSchema(partial=True)