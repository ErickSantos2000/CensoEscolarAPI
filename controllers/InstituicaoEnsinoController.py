from flask import current_app, request
from flask_restful import Resource
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError as DatabaseError

from schema.PaginacaoSchema import PaginacaoSchema
from service.InstituicaoEnsinoService import InstituicaoEnsinoService


def _is_unique_violation(error):
    original_error = error.orig
    if getattr(original_error, "sqlstate", None) == "23505":
        return True
    return "unique constraint failed" in str(original_error).lower()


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
            return resposta, 201
        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages,
            }, 400
        except IntegrityError as err:
            if _is_unique_violation(err):
                return {
                    "erro": "Já existe uma instituição de ensino com esse código de entidade"
                }, 409
            current_app.logger.exception("Erro ao cadastrar instituição de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500
        except DatabaseError:
            current_app.logger.exception("Erro ao cadastrar instituição de ensino")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500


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
            return {"erro": "Instituição não encontrada"}, 404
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
        except IntegrityError as err:
            if _is_unique_violation(err):
                return {
                    "erro": "Já existe uma instituição de ensino com esse código de entidade"
                }, 409
            current_app.logger.exception("Erro ao atualizar instituição de ensino")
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


class InstituicoesIndicadoresResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoService()

    # RF03: valida a UF e disponibiliza a contagem dos indicadores de infraestrutura.
    def get(self):
        valor_co_uf = request.args.get("co_uf")
        try:
            co_uf = int(valor_co_uf)
        except (TypeError, ValueError):
            return {"erro": "O parâmetro co_uf é obrigatório e deve ser numérico"}, 400

        if co_uf <= 0:
            return {"erro": "O parâmetro co_uf deve ser maior que zero"}, 400

        try:
            current_app.logger.info(
                "Consultando indicadores de infraestrutura da UF %s",
                co_uf,
            )
            resposta = self.service.get_indicadores_por_uf(co_uf)
            return resposta, 200
        except DatabaseError:
            current_app.logger.exception("Erro ao consultar indicadores por UF")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500