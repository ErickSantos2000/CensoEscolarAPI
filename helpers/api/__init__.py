from flask_restful import Api

from helpers.application import app
from controllers.IndexController import IndexResource, HealthResource
from controllers.InstituicaoEnsinoController import (InstituicoesResource, InstituicaoResource, )
from controllers.InstituicaoEnsinoCursosController import (
    CursoDaInstituicaoResource,
    CursosDaInstituicaoResource,
    CursosPorCoEntidadeResource,
)

api = Api(app)

api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")

api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")

api.add_resource(CursosDaInstituicaoResource, "/instituicoesensino/<int:id_instituicao>/cursos")
api.add_resource(
    CursoDaInstituicaoResource,
    "/instituicoesensino/<int:id_instituicao>/cursos/<int:id_vinculo>",
)
api.add_resource(CursosPorCoEntidadeResource, "/instituicoesensino/co-entidade/<string:co_entidade>/cursos",)