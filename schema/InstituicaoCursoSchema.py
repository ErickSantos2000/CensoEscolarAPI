from marshmallow import Schema, fields, validate


class InstituicaoCursoSchema(Schema):
    id_vinculo = fields.Int(dump_only=True)
    id_instituicao = fields.Int(dump_only=True)
    id_curso = fields.Int(dump_only=True)

    co_curso_educ_profissional = fields.Int(
        required=True,
        validate=validate.Range(min=0),
    )
    no_curso_educ_profissional = fields.Str(
        required=True,
        validate=validate.Length(min=1),
    )
    id_area_curso_profissional = fields.Int(
        required=True,
        validate=validate.Range(min=0),
    )
    no_area_curso_profissional = fields.Str(
        required=True,
        validate=validate.Length(min=1),
    )
    qt_curso_tec = fields.Int(
        load_default=0,
        validate=validate.Range(min=0),
    )
    qt_mat_curso_tec = fields.Int(
        load_default=0,
        validate=validate.Range(min=0),
    )