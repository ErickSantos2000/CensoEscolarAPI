from models.Curso import Curso


class CursoMapper:
    def __init__(self):
        self

    def to_entity(self, row):
        # mapeia a row do banco pra Curso
        curso = Curso(
            # atribui cada coluna do banco aos parametros do construtor
            id=row["id"],
            co_curso_educ_profissional=row["co_curso_educ_profissional"],
            no_curso_educ_profissional=row["no_curso_educ_profissional"],
            id_area_curso_profissional=row["id_area_curso_profissional"],
            no_area_curso_profissional=row["no_area_curso_profissional"],
            created=row["created"],
            ativo=row["ativo"]
        )

        return curso