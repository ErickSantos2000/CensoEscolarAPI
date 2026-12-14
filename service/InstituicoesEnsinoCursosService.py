from repository.InstituicaoCursoRepository import InstituicaoCursoRepository
from service.InstituicaoEnsinoService import InstituicaoEnsinoService
from schema.InstituicaoCursoSchema import InstituicaoCursoSchema


class InstituicaoEnsinoCursosService:

    def __init__(self):
        self.repository = InstituicaoCursoRepository()
        self.instituicao_service = InstituicaoEnsinoService()
        self.curso_schema = InstituicaoCursoSchema()

    def listar_cursos(self, id_instituicao):
        if not self.repository.instituicao_ativa(id_instituicao):
            return None

        cursos = self.repository.get_cursos_instituicao(id_instituicao)
        return self.curso_schema.dump(cursos, many=True)

    def cadastrar_curso(self, id_instituicao, json_data):
        data = self.curso_schema.load(json_data)
        curso = self.repository.post_curso_instituicao(
            id_instituicao,
            data,
        )
        return self.curso_schema.dump(curso) if curso is not None else None

    def atualizar_curso(self, id_instituicao, id_vinculo, json_data):
        data = self.curso_schema.load(json_data)
        curso = self.repository.put_curso_instituicao(
            id_instituicao,
            id_vinculo,
            data,
        )
        return self.curso_schema.dump(curso) if curso is not None else None

    def remover_curso(self, id_instituicao, id_vinculo):
        return self.repository.delete_curso_instituicao(
            id_instituicao,
            id_vinculo,
        )

    def listar_cursos_por_co_entidade(self, co_entidade):
        instituicao = self.instituicao_service.get_by_co_entidade(co_entidade)

        if instituicao is None:
            return None

        return {
            "id_instituicao": instituicao["id"],
            "co_entidade": instituicao["co_entidade"],
            "dados": self.repository.get_cursos_instituicao(instituicao["id"]),
        }