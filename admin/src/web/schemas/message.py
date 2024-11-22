from marshmallow import Schema, fields, post_load
from marshmallow.validate import Length, OneOf
from datetime import datetime

class MessageSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True, validate=Length(max=100))
    email = fields.Str(required=True,validate=Length(max=50))
    description = fields.Str(required=False, validate=Length(max=500))
    status = fields.Str(missing="created")
    created_at = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    closed_at = fields.DateTime(dump_only=True, default=lambda: datetime.now())
    
message_schema = MessageSchema()
create_message_schema = MessageSchema(only=("title", "email", "description", "status", "created_at", "closed_at"))