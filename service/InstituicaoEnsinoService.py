import math

from repository.InstituicaoEnsinoRepository import InstituicaoEnsinoRepository
from schema.InstituicaoEnsinoSchema import InstituicaoEnsinoSchema


class InstituicaoEnsinoService:

    def __init__(self):
        self.instituicoes_schema = InstituicaoEnsinoSchema()
        self.repository = InstituicaoEnsinoRepository()

    # RF03: encaminha ao repository a consulta dos indicadores agregados por UF.
    def get_indicadores_por_uf(self, co_uf):
        return self.repository.get_indicadores_por_uf(co_uf)

    def get_all(self, pagina, limite):
        offset = (pagina - 1) * limite

        instituicoes = self.repository.get_all_instituicoes(limite, offset)
        total = self.repository.count_instituicoes()

        instituicoes_ensino_response = self.instituicoes_schema.dump(instituicoes, many=True)

        return {
            "pagina": pagina,
            "limite": limite,
            "total": total,
            "total_paginas": math.ceil(total / limite),
            "dados": instituicoes_ensino_response
        }

    def get_by_id(self, id):
        instituicao = self.repository.get_by_id_instituicoes(id)

        if instituicao is None:
            return None

        return self.instituicoes_schema.dump(instituicao)

    def get_by_co_entidade(self, co_entidade):
        instituicao = self.repository.get_by_co_entidade_instituicoes(co_entidade)

        if instituicao is None:
            return None

        return self.instituicoes_schema.dump(instituicao)

    def create(self, json_data):
        # valida os dados (pode lançar ValidationError, tratado no controller)
        data = self.instituicoes_schema.load(json_data)

        instituicao = self.repository.post_instituicoes(data)
        return self.instituicoes_schema.dump(instituicao)

    def update(self, id, json_data):
        # valida os dados (pode lançar ValidationError, tratado no controller)
        data = self.instituicoes_schema.load(json_data)

        instituicao = self.repository.put_instituicoes(id, data)

        if instituicao is None:
            return None

        return self.instituicoes_schema.dump(instituicao)

    def delete(self, id):
        instituicao = self.repository.delete_instituicoes(id)

        if instituicao is None:
            return None

        return {
            "sucesso": True,
            "no_entidade": instituicao.no_entidade,
            "ativo": instituicao.ativo,
        }