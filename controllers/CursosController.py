from flask import Blueprint, request
from marshmallow import ValidationError

from schema.PaginacaoSchema import PaginacaoSchema
from service.CursoService import CursoService


cursos_bp = Blueprint("cursos", __name__)
curso_service = CursoService()
paginacao_schema = PaginacaoSchema()


@cursos_bp.get("/instituicoesensino/<int:id>/cursos")
def getCursosInstituicao(id):
    try:
        parametros = paginacao_schema.load(request.args.to_dict())
    except ValidationError as err:
        return {
            "erro": "Parâmetros de paginação inválidos",
            "campos": err.messages
        }, 400

    cursos = curso_service.get_all(
        id,
        parametros["pagina"],
        parametros["limite"]
    )

    if cursos is None:
        return {"erro": "Instituição não encontrada"}, 404

    return cursos, 200


@cursos_bp.get("/instituicoesensino/<int:id>/cursos/<int:curso_id>")
def getCursoInstituicao(id, curso_id):
    curso = curso_service.get_by_id(id, curso_id)
    if curso is None:
        return {"erro": "Instituição ou curso não encontrado"}, 404

    return curso, 200


@cursos_bp.post("/instituicoesensino/<int:id>/cursos")
def postCursoInstituicao(id):
    try:
        curso = curso_service.create(id, request.get_json())
    except ValidationError as err:
        return {
            "erro": "Dados inválidos",
            "campos": err.messages
        }, 400

    if curso is None:
        return {"erro": "Instituição não encontrada"}, 404

    return curso, 201


@cursos_bp.put("/instituicoesensino/<int:id>/cursos/<int:curso_id>")
def putCursoInstituicao(id, curso_id):
    try:
        curso = curso_service.update(id, curso_id, request.get_json())
    except ValidationError as err:
        return {
            "erro": "Dados inválidos",
            "campos": err.messages
        }, 400

    if curso is None:
        return {"erro": "Instituição ou curso não encontrado"}, 404

    return curso, 200


@cursos_bp.delete("/instituicoesensino/<int:id>/cursos/<int:curso_id>")
def deleteCursoInstituicao(id, curso_id):
    resposta = curso_service.delete(id, curso_id)
    if resposta is None:
        return {"erro": "Instituição ou curso não encontrado"}, 404

    return resposta, 200
