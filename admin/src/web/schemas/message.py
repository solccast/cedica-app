from src.core.consulta.models.consulta import EstadoConsulta
from marshmallow import Schema, fields, ValidationError
from marshmallow.validate import Length
from datetime import datetime

class EnumField(fields.Field):
    """Campo personalizado para manejar enums en marshmallow."""
    
    def __init__(self, enum, *args, **kwargs):
        self.enum = enum
        super().__init__(*args, **kwargs)

    def _serialize(self, value, attr, obj, **kwargs):
        if isinstance(value, self.enum):
            return value.value  # Devuelve el valor del enum
        raise ValidationError(f"El valor {value} no es un miembro válido de {self.enum}")

    def _deserialize(self, value, attr, data, **kwargs):
        try:
            return self.enum(value)  # Convierte el valor a un miembro del enum
        except ValueError:
            raise ValidationError(f"'{value}' no es un valor válido para {self.enum}")


class MessageSchema(Schema):
    """Esquema que representa mensajes para procesar con marshmallow."""

    id = fields.Int(dump_only=True)
    title = fields.Str(required=True, validate=Length(max=100))
    email = fields.Str(required=True, validate=Length(max=50))
    description = fields.Str(required=True, validate=Length(max=500))
    comment = fields.Str(required=False, validate=Length(max=300))
    status = EnumField(EstadoConsulta, required=False)  # Usamos EnumField
    created_at = fields.DateTime(required=False, dump_only=False, default=lambda: datetime.now())
    closed_at = fields.DateTime(required=False, dump_only=False, default=lambda: datetime.now())


message_schema = MessageSchema()
create_message_schema = MessageSchema(only=("title", "email", "description", "status", "created_at", "closed_at", "comment"))
message_response_schema = MessageSchema(only=("title", "email", "description", "status", "created_at", "closed_at"))