import math

from repository.CursoRepository import CursoRepository
from schema.CursoSchema import CursoSchema


class CursoService:

    def __init__(self):
        self.repository = CursoRepository()
        self.cursos_schema = CursoSchema()

    def get_all(self, id_instituicao, pagina, limite):
        instituicao = self.repository.getByIdInstituicao(id_instituicao)
        if instituicao is None:
            return None

        offset = (pagina - 1) * limite
        dataset = self.repository.getAllCursos(
            id_instituicao,
            limite,
            offset
        )
        total = self.repository.countCursos(id_instituicao)

        cursos = self.cursos_schema.dump(dataset, many=True)

        return {
            "instituicao_id": id_instituicao,
            "pagina": pagina,
            "limite": limite,
            "total": total,
            "total_paginas": math.ceil(total / limite),
            "cursos": cursos
        }

    def get_by_id(self, id_instituicao, id):
        if self.repository.getByIdInstituicao(id_instituicao) is None:
            return None

        row = self.repository.getByIdCurso(id_instituicao, id)
        if row is None:
            return None

        return self.cursos_schema.dump(row)

    def create(self, id_instituicao, json_data):
        if self.repository.getByIdInstituicao(id_instituicao) is None:
            return None

        data = self.cursos_schema.load(json_data)
        row = self.repository.postCurso(id_instituicao, data)
        return self.cursos_schema.dump(row)

    def update(self, id_instituicao, id, json_data):
        if self.repository.getByIdInstituicao(id_instituicao) is None:
            return None

        data = self.cursos_schema.load(json_data)
        row = self.repository.putCurso(id_instituicao, id, data)
        if row is None:
            return None

        return self.cursos_schema.dump(row)

    def delete(self, id_instituicao, id):
        if self.repository.getByIdInstituicao(id_instituicao) is None:
            return None

        row = self.repository.deleteCurso(id_instituicao, id)
        if row is None:
            return None

        return {
            "sucesso": True,
            "curso": self.cursos_schema.dump(row)
        }
