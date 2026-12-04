class Curso:
    def __init__(
        self,
        co_curso_educ_profissional,
        no_curso_educ_profissional,
        id_area_curso_profissional,
        no_area_curso_profissional,
        id=None,
        created=None,
        ativo=1
    ):
        self.id = id
        self.co_curso_educ_profissional = co_curso_educ_profissional
        self.no_curso_educ_profissional = no_curso_educ_profissional
        self.id_area_curso_profissional = id_area_curso_profissional
        self.no_area_curso_profissional = no_area_curso_profissional
        self.created = created
        self.ativo = ativo

    def to_dict(self):
        return {
            "co_curso_educ_profissional": self.co_curso_educ_profissional,
            "no_curso_educ_profissional": self.no_curso_educ_profissional,
            "no_area_curso_profissional": self.no_area_curso_profissional
        }