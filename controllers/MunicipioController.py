from flask import current_app
from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from service.MunicipioService import MunicipioService


class MunicipioResumoResource(Resource):
    def __init__(self):
        self.service = MunicipioService()

    # RF04: retorna instituições ativas e matrículas totais de um município.
    def get(self, id):
        if id <= 0:
            return {"erro": "O código do município deve ser maior que zero"}, 400

        try:
            current_app.logger.info("Consultando resumo do município %s", id)
            resposta = self.service.get_resumo(id)
            return resposta, 200
        except SQLAlchemyError:
            current_app.logger.exception("Erro ao consultar resumo do município")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500