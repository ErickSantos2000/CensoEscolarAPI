from flask import current_app, request
from flask_restful import Resource
from marshmallow import ValidationError
from psycopg.errors import UniqueViolation
from sqlalchemy.exc import SQLAlchemyError as DatabaseError

from schema.PaginacaoSchema import PaginacaoSchema
from service.InstituicaoEnsinoService import InstituicaoEnsinoService


class InstituicoesResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoService()
        self.paginacao_schema = PaginacaoSchema()

    def get(self):
        try:
            parametros = self.paginacao_schema.load(request.args.to_dict())
        except ValidationError as err:
            return {
                "erro": "Parâmetros de paginação inválidos",
                "campos": err.messages,
            }, 400

        try:
            current_app.logger.info(
                "Listando instituições de ensino: página %s, limite %s",
                parametros["pagina"],
                parametros["limite"],
            )
            resposta = self.service.get_all(
                parametros["pagina"],
                parametros["limite"],
            )
            return resposta, 200
        except DatabaseError:
            current_app.logger.exception("Erro ao listar instituições de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

    def post(self):
        try:
            current_app.logger.info("Cadastrando instituição de ensino")
            resposta = self.service.create(request.get_json())
        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages,
            }, 400
        except DatabaseError as err:
            if isinstance(err.orig, UniqueViolation):
                current_app.logger.warning(
                    "Tentativa de cadastrar instituição com código de entidade duplicado"
                )
                return {"erro": "Já existe uma instituição com esse código de entidade"}, 409
            current_app.logger.exception("Erro de integridade ao cadastrar instituição")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
        except DatabaseError:
            current_app.logger.exception("Erro ao cadastrar instituição de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

        return resposta, 201


class InstituicaoResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoService()

    def get(self, id):
        try:
            current_app.logger.info("Consultando instituição de ensino de id %s", id)
            resposta = self.service.get_by_id(id)
        except DatabaseError:
            current_app.logger.exception("Erro ao consultar instituição de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

        if resposta is None:
            return "instituição não encontrada", 404
        return resposta, 200

    def put(self, id):
        try:
            current_app.logger.info("Atualizando instituição de ensino de id %s", id)
            resposta = self.service.update(id, request.get_json())
        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages,
            }, 400
        except DatabaseError as err:
            if isinstance(err.orig, UniqueViolation):
                current_app.logger.warning(
                    "Tentativa de atualizar instituição para código de entidade duplicado"
                )
                return {"erro": "Já existe uma instituição com esse código de entidade"}, 409
            current_app.logger.exception("Erro de integridade ao atualizar instituição")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
        except DatabaseError:
            current_app.logger.exception("Erro ao atualizar instituição de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

        if resposta is None:
            return {"erro": "Instituição não encontrada"}, 404
        return resposta, 200

    def delete(self, id):
        try:
            current_app.logger.info("Removendo instituição de ensino de id %s", id)
            resposta = self.service.delete(id)
        except DatabaseError:
            current_app.logger.exception("Erro ao remover instituição de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500

        if resposta is None:
            return {"erro": "Instituição não encontrada"}, 404
        return resposta, 200