import unittest

from flask import Flask
from flask_restful import Api

from controllers.InstituicaoEnsinoController import InstituicoesIndicadoresResource
from helpers.database import db
from models.InstituicaoEnsino import InstituicaoEnsino


test_app = Flask(__name__)
test_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
test_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
test_app.config["TESTING"] = True
db.init_app(test_app)

api = Api(test_app)
api.add_resource(InstituicoesIndicadoresResource, "/instituicoesensino/indicadores")


class InstituicaoIndicadoresApiTestCase(unittest.TestCase):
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
                    in_internet=True,
                    in_biblioteca=True,
                    in_lab_informatica=True,
                    in_quadra=True,
                    in_acessibilidade=True,
                    in_agua_potavel=True,
                    in_esgoto=True,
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
                    in_biblioteca=True,
                    in_quadra=True,
                    in_agua_potavel=True,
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
                    in_internet=True,
                    in_biblioteca=True,
                    in_lab_informatica=True,
                    in_quadra=True,
                    in_acessibilidade=True,
                    in_agua_potavel=True,
                    in_esgoto=True,
                    ativo=0,
                ),
            ]
            db.session.add_all(instituicoes)
            db.session.commit()

        self.client = test_app.test_client()

    def tearDown(self):
        with test_app.app_context():
            db.session.remove()

    def test_counts_all_indicators_and_only_active_schools(self):
        resposta = self.client.get("/instituicoesensino/indicadores?co_uf=99")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.get_json(),
            {
                "qt_instituicao_ensino": 2,
                "qt_internet": 1,
                "qt_biblioteca": 2,
                "qt_lab_informatica": 1,
                "qt_quadra": 2,
                "qt_acessibilidade": 1,
                "qt_agua_potavel": 2,
                "qt_esgoto": 1,
            },
        )

    def test_requires_positive_numeric_uf(self):
        for url in (
            "/instituicoesensino/indicadores",
            "/instituicoesensino/indicadores?co_uf=abc",
            "/instituicoesensino/indicadores?co_uf=0",
        ):
            with self.subTest(url=url):
                resposta = self.client.get(url)
                self.assertEqual(resposta.status_code, 400)

    def test_returns_zero_counts_for_uf_without_schools(self):
        resposta = self.client.get("/instituicoesensino/indicadores?co_uf=25")

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.get_json(),
            {
                "qt_instituicao_ensino": 0,
                "qt_internet": 0,
                "qt_biblioteca": 0,
                "qt_lab_informatica": 0,
                "qt_quadra": 0,
                "qt_acessibilidade": 0,
                "qt_agua_potavel": 0,
                "qt_esgoto": 0,
            },
        )


if __name__ == "__main__":
    unittest.main()