from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from psycopg.errors import UniqueViolation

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

        resposta = self.service.get_all(
            parametros["pagina"],
            parametros["limite"],
        )
        return resposta, 200

    def post(self):
        try:
            resposta = self.service.create(request.get_json())
        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages,
            }, 400
        except UniqueViolation:
            return {"erro": "Já existe uma instituição com esse código de entidade"}, 409

        return resposta, 201


class InstituicaoResource(Resource):
    def __init__(self):
        self.service = InstituicaoEnsinoService()

    def get(self, id):
        resposta = self.service.get_by_id(id)
        if resposta is None:
            return "instituição não encontrada", 404
        return resposta, 200

    def put(self, id):
        try:
            resposta = self.service.update(id, request.get_json())
        except ValidationError as err:
            return {
                "erro": "Dados inválidos",
                "campos": err.messages,
            }, 400
        except UniqueViolation:
            return {"erro": "Já existe uma instituição com esse código de entidade"}, 409

        if resposta is None:
            return {"erro": "Instituição não encontrada"}, 404
        return resposta, 200

    def delete(self, id):
        resposta = self.service.delete(id)
        if resposta is None:
            return {"erro": "Instituição não encontrada"}, 404
        return resposta, 200