from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from sqlalchemy.exc import SQLAlchemyError as DatabaseError

from helpers.logger import logger
from repository.InstituicaoCursoRepository import CursoJaVinculadoError
from service.InstituicoesEnsinoCursosService import InstituicaoEnsinoCursosService


class _CursoResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoCursosService()

    def erro_banco(self, operacao):
        logger.exception(operacao)
        return {"mensagem": "Problema ao estabelecer a conexão"}, 500


class CursosDaInstituicaoResource(_CursoResource):
    def get(self, id_instituicao):
        try:
            logger.info("Listando cursos da instituição %s", id_instituicao)
            cursos = self.service.listar_cursos(id_instituicao)
        except DatabaseError:
            return self.erro_banco("Erro ao listar cursos da instituição")

        if cursos is None:
            return {"erro": "Instituição não encontrada ou inativa"}, 404

        return {
            "id_instituicao": id_instituicao,
            "dados": cursos,
        }, 200

    def post(self, id_instituicao):
        try:
            logger.info("Cadastrando curso para a instituição %s", id_instituicao)
            curso = self.service.cadastrar_curso(
                id_instituicao,
                request.get_json(),
            )
            if curso is None:
                return {"erro": "Instituição não encontrada ou inativa"}, 404
            return curso, 201
        except ValidationError as err:
            logger.warning(
                "Dados inválidos ao cadastrar curso da instituição %s: %s",
                id_instituicao,
                err.messages,
            )
            return {"erro": "Dados inválidos", "campos": err.messages}, 400
        except CursoJaVinculadoError:
            logger.warning("Curso já vinculado à instituição %s", id_instituicao)
            return {"erro": "Este curso já está vinculado à instituição"}, 409
        except DatabaseError:
            return self.erro_banco("Erro ao cadastrar curso da instituição")


class CursoDaInstituicaoResource(_CursoResource):
    def put(self, id_instituicao, id_vinculo):
        try:
            logger.info(
                "Atualizando vínculo %s da instituição %s",
                id_vinculo,
                id_instituicao,
            )
            curso = self.service.atualizar_curso(
                id_instituicao,
                id_vinculo,
                request.get_json(),
            )
        except ValidationError as err:
            logger.warning(
                "Dados inválidos ao atualizar vínculo %s da instituição %s: %s",
                id_vinculo,
                id_instituicao,
                err.messages,
            )
            return {"erro": "Dados inválidos", "campos": err.messages}, 400

        except DatabaseError:
            return self.erro_banco("Erro ao atualizar curso da instituição")

        if curso is None:
            return {"erro": "Curso não encontrado para esta instituição"}, 404
        return curso, 200

    def delete(self, id_instituicao, id_vinculo):
        try:
            logger.info(
                "Removendo vínculo %s da instituição %s",
                id_vinculo,
                id_instituicao,
            )
            removido = self.service.remover_curso(id_instituicao, id_vinculo)
        except DatabaseError:
            return self.erro_banco("Erro ao remover curso da instituição")

        if not removido:
            return {"erro": "Curso não encontrado para esta instituição"}, 404
        return "", 204


class CursosPorCoEntidadeResource(_CursoResource):
    def get(self, co_entidade):
        try:
            logger.info("Consultando cursos da entidade %s", co_entidade)
            resposta = self.service.listar_cursos_por_co_entidade(co_entidade)
        except DatabaseError:
            return self.erro_banco("Erro ao consultar cursos por código de entidade")

        if resposta is None:
            return {"erro": "Instituição não encontrada ou inativa"}, 404
        return resposta, 200