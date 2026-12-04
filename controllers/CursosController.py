from flask import Blueprint, request
from marshmallow import ValidationError

from schema.PaginacaoSchema import PaginacaoSchema
from service.CursoService import CursoService

curso_bp = Blueprint("curso", __name__)

curso_service = CursoService()
paginacao_schema = PaginacaoSchema()


@curso_bp.get("/cursos")
def get_all_cursos():
    try:
        parametros = paginacao_schema.load(request.args.to_dict())
    except ValidationError as err:
        return {
            "erro": "Parâmetros de paginação inválidos",
            "campos": err.messages
        }, 400

    cursos_response = curso_service.get_all(
        parametros["pagina"],
        parametros["limite"]
    )

    return cursos_response, 200


@curso_bp.get("/cursos/<int:id>")
def get_by_id_cursos(id):
    curso_response = curso_service.get_by_id(id)

    if curso_response is None:
        return {"erro": "Curso não encontrado"}, 404

    return curso_response, 200


@curso_bp.post("/cursos")
def post_cursos():
    try:
        curso_response = curso_service.create(request.get_json())
    except ValidationError as err:
        return {
            "erro": "Dados inválidos",
            "campos": err.messages
        }, 400

    return curso_response, 201


@curso_bp.put("/cursos/<int:id>")
def put_cursos(id):
    try:
        curso_response = curso_service.update(id, request.get_json())
    except ValidationError as err:
        return {
            "erro": "Dados inválidos",
            "campos": err.messages
        }, 400

    if curso_response is None:
        return {"erro": "Curso não encontrado"}, 404

    return curso_response, 200


@curso_bp.delete("/cursos/<int:id>")
def delete_cursos(id):
    resposta = curso_service.delete(id)

    if resposta is None:
        return {"erro": "Curso não encontrado"}, 404

    return resposta, 200