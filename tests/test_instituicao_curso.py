import unittest

from flask import Flask
from flask_restful import Api

from controllers.InstituicaoEnsinoCursosController import (
    CursoDaInstituicaoResource,
    CursosDaInstituicaoResource,
    CursosPorCoEntidadeResource,
)
from helpers.database import db
from models.InstituicaoEnsino import InstituicaoEnsino


test_app = Flask(__name__)
test_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
test_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
test_app.config["TESTING"] = True
db.init_app(test_app)

api = Api(test_app)
api.add_resource(
    CursosDaInstituicaoResource,
    "/instituicoesensino/<int:id_instituicao>/cursos",
)
api.add_resource(
    CursoDaInstituicaoResource,
    "/instituicoesensino/<int:id_instituicao>/cursos/<int:id_vinculo>",
)
api.add_resource(
    CursosPorCoEntidadeResource,
    "/instituicoesensino/co-entidade/<string:co_entidade>/cursos",
)


class InstituicaoCursoApiTestCase(unittest.TestCase):
    def setUp(self):
        with test_app.app_context():
            db.drop_all()
            db.create_all()
            instituicao = InstituicaoEnsino(
                no_entidade="Escola Teste",
                co_entidade="123456789",
                no_uf="Estado Teste",
                sg_uf="ET",
                co_uf=99,
                no_municipio="Município Teste",
                co_municipio=999,
                nu_ano_censo=2025,
            )
            db.session.add(instituicao)
            db.session.commit()
            self.id_instituicao = instituicao.id

        self.client = test_app.test_client()

    def tearDown(self):
        with test_app.app_context():
            db.session.remove()

    def test_crud_and_reactivate_course_link(self):
        endpoint = f"/instituicoesensino/{self.id_instituicao}/cursos"
        dados_curso = {
            "co_curso_educ_profissional": 1001,
            "no_curso_educ_profissional": "Curso Técnico",
            "id_area_curso_profissional": 1,
            "no_area_curso_profissional": "Informação e Comunicação",
            "qt_curso_tec": 2,
            "qt_mat_curso_tec": 30,
        }

        resposta = self.client.post(endpoint, json=dados_curso)
        self.assertEqual(resposta.status_code, 201)
        id_vinculo = resposta.get_json()["id_vinculo"]

        resposta = self.client.get(endpoint)
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.get_json()["dados"]), 1)

        dados_atualizados = {
            **dados_curso,
            "no_curso_educ_profissional": "Curso Técnico Atualizado",
            "qt_mat_curso_tec": 45,
        }
        resposta = self.client.put(
            f"{endpoint}/{id_vinculo}",
            json=dados_atualizados,
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.get_json()["no_curso_educ_profissional"],
            "Curso Técnico Atualizado",
        )

        resposta = self.client.post(endpoint, json=dados_atualizados)
        self.assertEqual(resposta.status_code, 409)

        resposta = self.client.delete(f"{endpoint}/{id_vinculo}")
        self.assertEqual(resposta.status_code, 204)
        self.assertEqual(self.client.get(endpoint).get_json()["dados"], [])

        resposta = self.client.post(endpoint, json=dados_atualizados)
        self.assertEqual(resposta.status_code, 201)
        self.assertEqual(resposta.get_json()["id_vinculo"], id_vinculo)

    def test_rejects_invalid_payload_and_unknown_institution(self):
        endpoint = f"/instituicoesensino/{self.id_instituicao}/cursos"
        resposta = self.client.post(endpoint, json={"co_curso_educ_profissional": 1001})
        self.assertEqual(resposta.status_code, 400)

        resposta = self.client.get("/instituicoesensino/999999/cursos")
        self.assertEqual(resposta.status_code, 404)


if __name__ == "__main__":
    unittest.main()