import unittest

from flask import Flask
from flask_restful import Api

from controllers.InstituicaoEnsinoController import InstituicaoResource
from helpers.database import db
from models.InstituicaoEnsino import InstituicaoEnsino


test_app = Flask(__name__)
test_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
test_app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
test_app.config["TESTING"] = True
db.init_app(test_app)

api = Api(test_app)
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")


class InstituicaoEnsinoApiTestCase(unittest.TestCase):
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
                ),
            ]
            db.session.add_all(instituicoes)
            db.session.commit()
            self.id_instituicao = instituicoes[0].id

        self.client = test_app.test_client()

    def tearDown(self):
        with test_app.app_context():
            db.session.remove()

    def test_put_returns_conflict_for_duplicate_co_entidade(self):
        dados_atualizados = {
            "no_entidade": "Escola A Atualizada",
            "co_entidade": "22222222",
            "no_uf": "Estado Teste",
            "sg_uf": "ET",
            "co_uf": 99,
            "no_municipio": "Município Teste",
            "co_municipio": 999,
            "nu_ano_censo": 2025,
            "qt_mat_bas": 0,
            "qt_mat_inf": 0,
            "qt_mat_fund": 0,
            "qt_mat_med": 0,
            "qt_mat_prof": 0,
            "qt_mat_eja": 0,
            "qt_mat_esp": 0,
            "ativo": 1,
        }

        resposta = self.client.put(
            f"/instituicoesensino/{self.id_instituicao}",
            json=dados_atualizados,
        )

        self.assertEqual(resposta.status_code, 409)
        self.assertIn("código de entidade", resposta.get_json()["erro"])

        resposta = self.client.get(f"/instituicoesensino/{self.id_instituicao}")
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.get_json()["co_entidade"], "11111111")


if __name__ == "__main__":
    unittest.main()