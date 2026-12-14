from repository.MunicipioRepository import MunicipioRepository


class MunicipioService:

    def __init__(self):
        self.repository = MunicipioRepository()

    # RF04: encaminha a consulta do resumo municipal ao repository.
    def get_resumo(self, co_municipio):
        return self.repository.get_resumo(co_municipio)