from marshmallow import Schema, fields, post_load
from marshmallow.validate import Length, OneOf
from datetime import datetime

class ArticleSchema(Schema):
    id = fields.Int(dump_only=True)
    author = fields.Str(required=True, validate=Length(max=100))
    created = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    publicated_at = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    updated_at = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    title = fields.Str(required=True, validate=Length(max=100))
    resume = fields.Str(validate=Length(max=300))
    content = fields.Str(required=True, validate=Length(max=500))
    state = fields.Str(missing="Borrador",validate=OneOf(["Borrador", "Publicado", "Archivado"]))


article_schema = ArticleSchema()
simple_article_schema = ArticleSchema(only=("publicated_at", "title", "resume")) # Usado en modulo 3 del portal publico
articles_schema = ArticleSchema(many=True)
create_article_schema = ArticleSchema(only=("created", "title", "resume", "content", "author", "state"))