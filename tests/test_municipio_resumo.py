import unittest

from flask import Flask
from flask_restful import Api

from controllers.MunicipioController import MunicipioResumoResource
from helpers.database import db
from models.InstituicaoEnsino import InstituicaoEnsino


test_app = Flask(__name__)
test_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
test_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
test_app.config["TESTING"] = True
db.init_app(test_app)

api = Api(test_app)
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")


class MunicipioResumoApiTestCase(unittest.TestCase):
    def setUp(self):
        with test_app.app_context():
            db.drop_all()
            db.create_all()
            instituicoes = [
                InstituicaoEnsino(
                    no_entidade="Escola A",
                    co_entidade="11111111",
                    no_uf="Estado Teste",
                    sg_uf="ET",
                    co_uf=99,
                    no_municipio="Município Teste",
                    co_municipio=999,
                    nu_ano_censo=2025,
                    qt_mat_bas=300,
                    qt_mat_inf=300,
                    qt_mat_fund=200,
                ),
                InstituicaoEnsino(
                    no_entidade="Escola B",
                    co_entidade="22222222",
                    no_uf="Estado Teste",
                    sg_uf="ET",
                    co_uf=99,
                    no_municipio="Município Teste",
                    co_municipio=999,
                    nu_ano_censo=2025,
                    qt_mat_bas=450,
                    qt_mat_fund=450,
                ),
                InstituicaoEnsino(
                    no_entidade="Escola Inativa",
                    co_entidade="33333333",
                    no_uf="Estado Teste",
                    sg_uf="ET",
                    co_uf=99,
                    no_municipio="Município Teste",
                    co_municipio=999,
                    nu_ano_censo=2025,
                    qt_mat_bas=900,
                    ativo=0,
                ),
                InstituicaoEnsino(
                    no_entidade="Escola de Outro Município",
                    co_entidade="44444444",
                    no_uf="Estado Teste",
                    sg_uf="ET",
                    co_uf=99,
                    no_municipio="Outro Município",
                    co_municipio=998,
                    nu_ano_censo=2025,
                    qt_mat_bas=100,
                ),
            ]
            db.session.add_all(instituicoes)
            db.session.commit()

        self.client = test_app.test_client()

    def tearDown(self):
        with test_app.app_context():
            db.session.remove()

    def test_sums_basic_enrollments_and_counts_only_active_schools(self):
        resposta = self.client.get("/municipios/999/resumo")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.get_json(),
            {"qt_instituicao_ensino": 2, "qt_matricula": 750},
        )

    def test_returns_zero_counts_for_municipality_without_schools(self):
        resposta = self.client.get("/municipios/997/resumo")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.get_json(),
            {"qt_instituicao_ensino": 0, "qt_matricula": 0},
        )

    def test_rejects_non_positive_municipality_code(self):
        resposta = self.client.get("/municipios/0/resumo")

        self.assertEqual(resposta.status_code, 400)


if __name__ == "__main__":
    unittest.main()