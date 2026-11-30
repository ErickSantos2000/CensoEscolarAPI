from marshmallow import Schema, fields, validate


class CursoSchema(Schema):
    id = fields.Int(dump_only=True)
    id_instituicao = fields.Int(dump_only=True)
    id_curso = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )
    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=0)
    )

    qt_curso_tec = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_iftp = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_iftp_mt = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_mt = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_iftp_otme = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_otme = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_iftp_oe = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_oe = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_nm = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_nm = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_conc = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_conc = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_subs = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_subs = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_iftp_ct = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_iftp_ct = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_curso_tec_eja = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_curso_tec_eja = fields.Int(load_default=0, validate=validate.Range(min=0))

    created = fields.DateTime(dump_only=True)
    ativo = fields.Int(dump_only=True)
