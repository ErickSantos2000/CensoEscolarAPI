from repository.InstituicaoCursoRepository import InstituicaoCursoRepository


class InstituicaoEnsinoCursosService:

    def __init__(self):
        self.repository = InstituicaoCursoRepository()

    def listar_cursos(self, id_instituicao):
        if not self.repository.instituicao_ativa(id_instituicao):
            return None

        return self.repository.get_cursos_instituicao(
            id_instituicao
        )