from flask import Blueprint, request
from marshmallow import ValidationError

from schema.PaginacaoSchema import PaginacaoSchema
from service.InstituicaoEnsinoService import InstituicaoEnsinoService

instituicao_bp = Blueprint("instituicoesensino", __name__)

instituicao_ensino_service = InstituicaoEnsinoService()
paginacao_schema = PaginacaoSchema()


@instituicao_bp.get("/instituicoesensino")
def get_all_instituicoes():
    try:
        parametros = paginacao_schema.load(request.args.to_dict())
    except ValidationError as err:
        return {
            "erro": "Parâmetros de paginação inválidos",
            "campos": err.messages
        }, 400

    instituicoes_ensino_response = instituicao_ensino_service.get_all(
        parametros["pagina"],
        parametros["limite"]
    )

    return instituicoes_ensino_response, 200


@instituicao_bp.get("/instituicoesensino/<int:id>")
def get_by_id_instituicoes(id):
    instituicao_ensino_response = instituicao_ensino_service.get_by_id(id)

    if instituicao_ensino_response is None:
        return "instituição não encontrada", 404

    return instituicao_ensino_response, 200


@instituicao_bp.post("/instituicoesensino")
def post_instituicoes():
    # Entrada do dado em Json.
    # Validação.
    try:
        instituicao_ensino_response = instituicao_ensino_service.create(request.get_json())
    except ValidationError as err:
        return {
            "erro": "Dados inválidos",
            "campos": err.messages
        }, 400

    # Retorno.
    # Dado de entrada com identificador.
    return instituicao_ensino_response, 201


@instituicao_bp.put("/instituicoesensino/<int:id>")
def put_instituicoes(id):
    try:
        instituicao_ensino_response = instituicao_ensino_service.update(id, request.get_json())

        if instituicao_ensino_response is None:
            return {"erro": "Instituição não encontrada"}, 404

    except ValidationError as err:
        return {
            "erro": "Dados inválidos",
            "campos": err.messages
        }, 400

    return instituicao_ensino_response, 200


@instituicao_bp.delete("/instituicoesensino/<int:id>")
def delete_instituicoes(id):
    resposta = instituicao_ensino_service.delete(id)

    if resposta is None:
        return {"erro": "Instituição não encontrada"}, 404

    return resposta, 200