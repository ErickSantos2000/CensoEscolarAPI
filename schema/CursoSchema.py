from marshmallow import Schema, fields, validate


class CursoSchema(Schema):

    id = fields.Int(dump_only=True)

    co_curso_educ_profissional = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    no_curso_educ_profissional = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    id_area_curso_profissional = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    no_area_curso_profissional = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=255)
    )

    ativo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    created = fields.Str(
        dump_only=True
    )