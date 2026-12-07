from repository.InstituicaoCursoRepository import InstituicaoCursoRepository
from service.InstituicaoEnsinoService import InstituicaoEnsinoService


class InstituicaoEnsinoCursosService:

    def __init__(self):
        self.repository = InstituicaoCursoRepository()
        self.instituicao_service = InstituicaoEnsinoService()

    def listar_cursos(self, id_instituicao):
        if not self.repository.instituicao_ativa(id_instituicao):
            return None

        return self.repository.get_cursos_instituicao(
            id_instituicao
        )

    def listar_cursos_por_co_entidade(self, co_entidade):
        instituicao = self.instituicao_service.get_by_co_entidade(co_entidade)

        if instituicao is None:
            return None

        return {
            "id_instituicao": instituicao["id"],
            "co_entidade": instituicao["co_entidade"],
            "ano_censo": instituicao["nu_ano_censo"],
            "dados": self.repository.get_cursos_instituicao(instituicao["id"]),
        }