from marshmallow import Schema, fields, validate


class PaginacaoSchema(Schema):
    class Meta:
        unknown = "exclude"

    pagina = fields.Int(
        load_default=1,
        validate=validate.Range(min=1)
    )

    limite = fields.Int(
        load_default=10,
        validate=validate.Range(min=1, max=100)
    )
