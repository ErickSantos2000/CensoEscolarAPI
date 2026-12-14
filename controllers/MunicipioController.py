from flask_restful import Resource
from sqlalchemy.exc import SQLAlchemyError

from helpers.logger import logger
from service.MunicipioService import MunicipioService


class MunicipioResumoResource(Resource):
    def __init__(self):
        self.service = MunicipioService()

    # RF04: retorna instituições ativas e matrículas totais de um município.
    def get(self, id):
        if id <= 0:
            logger.warning("Código de município inválido: %s", id)
            return {"erro": "O código do município deve ser maior que zero"}, 400

        try:
            logger.info("Consultando resumo do município %s", id)
            resposta = self.service.get_resumo(id)
            return resposta, 200
        except SQLAlchemyError:
            logger.exception("Erro ao consultar resumo do município")
            return {"mensagem": "Problema ao estabelecer a conexão"}, 500