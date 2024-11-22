from marshmallow import Schema, fields, post_load
from marshmallow.validate import Length, OneOf
from datetime import datetime

class MessageSchema(Schema):
    """Esquema que representa mensajes dejados en el portal para procesar con marshmellow""" 
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True, validate=Length(max=100))
    email = fields.Str(required=True,validate=Length(max=50))
    description = fields.Str(required=True, validate=Length(max=500))
    comment = fields.Str(required=False, validate=Length(max=300))
    status = fields.Str(required=True)
    created_at = fields.DateTime(required=True, dump_only=False, default=lambda: datetime.now())
    closed_at = fields.DateTime(required=True, dump_only=False, default=lambda: datetime.now())
    
message_schema = MessageSchema()
create_message_schema = MessageSchema(only=("title", "email", "description", "status", "created_at", "closed_at", "comment"))