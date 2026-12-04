import math

from mapper.CursoMapper import CursoMapper
from repository.CursoRepository import CursoRepository
from schema.CursoSchema import CursoSchema


class CursoService:

    def __init__(self):
        self.cursos_schema = CursoSchema()
        self.curso_mapper = CursoMapper()
        self.repository = CursoRepository()

    def get_all(self, pagina, limite):
        lista_cursos = []

        offset = (pagina - 1) * limite

        dataset = self.repository.get_all_cursos(limite, offset)
        total = self.repository.count_cursos()

        # percorre cada linha da tupla retornada pelo dataset
        for row in dataset:
            curso = self.curso_mapper.to_entity(row)
            lista_cursos.append(curso)

        # converte e monta a lista de resposta com todos os cursos do banco
        cursos_response = self.cursos_schema.dump(lista_cursos, many=True)

        return {
            "pagina": pagina,
            "limite": limite,
            "total": total,
            "total_paginas": math.ceil(total / limite),
            "dados": cursos_response
        }

    def get_by_id(self, id):
        row = self.repository.get_by_id_cursos(id)

        # retorna None quando não encontra (o controller devolve o 404)
        if row is None:
            return None

        curso = self.curso_mapper.to_entity(row)

        curso_response = self.cursos_schema.dump(curso)

        return curso_response

    def create(self, json_data):
        # valida os dados (pode lançar ValidationError, tratado no controller)
        data = self.cursos_schema.load(json_data)

        row = self.repository.post_cursos(data)

        curso = self.curso_mapper.to_entity(row)

        curso_response = self.cursos_schema.dump(curso)

        return curso_response

    def update(self, id, json_data):
        # valida os dados (pode lançar ValidationError, tratado no controller)
        data = self.cursos_schema.load(json_data)

        row = self.repository.put_cursos(id, data)

        # retorna None quando não encontra (o controller devolve o 404)
        if row is None:
            return None

        curso = self.curso_mapper.to_entity(row)

        curso_response = self.cursos_schema.dump(curso)

        return curso_response

    def delete(self, id):
        row = self.repository.delete_cursos(id)

        if row is None:
            return None

        # com dict_row as colunas são acessadas pelo nome
        nome = row["no_curso_educ_profissional"]
        ativo = row["ativo"]

        return {"sucesso": True, "no_curso_educ_profissional": nome, "ativo": ativo}