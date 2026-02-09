from marshmallow import Schema, fields

class TaskSchema(Schema):
    id = fields.Int()
    title = fields.Str()
    description = fields.Str()
    status = fields.Str()
    created_by = fields.Int()
    created_at = fields.DateTime()
