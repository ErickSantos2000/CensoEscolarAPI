import math

from mapper.InstituicaoEnsinoMapper import InstituicaoEnsinoMapper
from repository.InstituicaoEscolarRepository import InstituicaoEnsinoRepository
from schema.InstituicaoEnsinoSchema import InstituicaoEnsinoSchema


class InstituicaoEnsinoService:

    def __init__(self):
        self.instituicoes_schema = InstituicaoEnsinoSchema()
        self.instituicao_ensino_mapper = InstituicaoEnsinoMapper()
        self.repository = InstituicaoEnsinoRepository()

    def get_all(self, pagina, limite):
        lista_instituicoes_ensino = []

        offset = (pagina - 1) * limite

        dataset = self.repository.get_all_instituicoes(limite, offset)
        total = self.repository.count_instituicoes()

        # percorre cada linha da tupla retornada pelo dataset
        for row in dataset:
            instituicao_ensino = self.instituicao_ensino_mapper.to_entity(row)
            lista_instituicoes_ensino.append(instituicao_ensino)

        # converte e monta a lista de resposta com todas as instituições de ensino do banco
        instituicoes_ensino_response = self.instituicoes_schema.dump(lista_instituicoes_ensino, many=True)

        return {
            "pagina": pagina,
            "limite": limite,
            "total": total,
            "total_paginas": math.ceil(total / limite),
            "dados": instituicoes_ensino_response
        }

    def get_by_id(self, id):
        row = self.repository.get_by_id_instituicoes(id)

        # retorna None quando não encontra (o controller devolve o 404)
        if row is None:
            return None

        instituicao_ensino = self.instituicao_ensino_mapper.to_entity(row)

        instituicao_ensino_response = self.instituicoes_schema.dump(instituicao_ensino)

        return instituicao_ensino_response

    def get_by_co_entidade(self, co_entidade):
        row = self.repository.get_by_co_entidade_instituicoes(co_entidade)

        if row is None:
            return None

        instituicao_ensino = self.instituicao_ensino_mapper.to_entity(row)

        return self.instituicoes_schema.dump(instituicao_ensino)

    def create(self, json_data):
        # valida os dados (pode lançar ValidationError, tratado no controller)
        data = self.instituicoes_schema.load(json_data)

        row = self.repository.post_instituicoes(data)

        instituicao_ensino = self.instituicao_ensino_mapper.to_entity(row)

        instituicao_ensino_response = self.instituicoes_schema.dump(instituicao_ensino)

        return instituicao_ensino_response

    def update(self, id, json_data):
        # valida os dados (pode lançar ValidationError, tratado no controller)
        data = self.instituicoes_schema.load(json_data)

        row = self.repository.put_instituicoes(id, data)

        # retorna None quando não encontra (o controller devolve o 404)
        if row is None:
            return None

        instituicao_ensino = self.instituicao_ensino_mapper.to_entity(row)

        instituicao_ensino_response = self.instituicoes_schema.dump(instituicao_ensino)

        return instituicao_ensino_response

    def delete(self, id):
        row = self.repository.delete_instituicoes(id)

        if row is None:
            return None

        # com dict_row as colunas são acessadas pelo nome
        nome = row["no_entidade"]
        ativo = row["ativo"]

        return {"sucesso": True, "no_entidade": nome, "ativo": ativo}