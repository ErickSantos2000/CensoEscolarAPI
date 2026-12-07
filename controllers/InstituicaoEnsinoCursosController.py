from flask_restful import Resource

from service.InstituicoesEnsinoCursosService import InstituicaoEnsinoCursosService


class CursosDaInstituicaoResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoCursosService()

    def get(self, id_instituicao):
        cursos = self.service.listar_cursos(id_instituicao)
        if cursos is None:
            return {"erro": "Instituição não encontrada ou inativa"}, 404

        return {
            "id_instituicao": id_instituicao,
            "dados": cursos,
        }, 200


class CursosPorCoEntidadeResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoCursosService()

    def get(self, co_entidade):
        resposta = self.service.listar_cursos_por_co_entidade(co_entidade)
        if resposta is None:
            return {"erro": "Instituição não encontrada ou inativa"}, 404
        return resposta, 200