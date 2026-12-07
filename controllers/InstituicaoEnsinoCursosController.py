from flask import Blueprint

from service.InstituicoesEnsinoCursosService import InstituicaoEnsinoCursosService

instituicao_ensino_cursos_bp = Blueprint(
    "instituicao_ensino_cursos",
    __name__,
    url_prefix="/instituicoesensino",
)

service = InstituicaoEnsinoCursosService()


@instituicao_ensino_cursos_bp.get("/<int:id_instituicao>/cursos")
def listar_cursos_instituicao(id_instituicao):
    cursos = service.listar_cursos(id_instituicao)

    if cursos is None:
        return {"erro": "Instituição não encontrada ou inativa"}, 404

    return {
        "id_instituicao": id_instituicao,
        "ano_censo": 2025,
        "dados": cursos,
    }, 200


@instituicao_ensino_cursos_bp.get(
    "/co-entidade/<string:co_entidade>/cursos"
)
def listar_cursos_por_co_entidade(co_entidade):
    cursos = service.listar_cursos_por_co_entidade(co_entidade)

    if cursos is None:
        return {"erro": "Instituição não encontrada ou inativa"}, 404

    return cursos, 200