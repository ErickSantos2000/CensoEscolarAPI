from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import db
from models.Curso import Curso
from models.InstituicaoCurso import InstituicaoCurso
from models.InstituicaoEnsino import InstituicaoEnsino


CAMPOS_CURSO = (
    "co_curso_educ_profissional",
    "no_curso_educ_profissional",
    "id_area_curso_profissional",
    "no_area_curso_profissional",
)


class CursoJaVinculadoError(Exception):
    pass


def consulta_cursos_instituicao():
    return (
        select(
            InstituicaoCurso.id.label("id_vinculo"),
            InstituicaoCurso.id_instituicao,
            InstituicaoCurso.id_curso,
            Curso.co_curso_educ_profissional,
            Curso.no_curso_educ_profissional,
            Curso.id_area_curso_profissional,
            Curso.no_area_curso_profissional,
            InstituicaoCurso.qt_curso_tec,
            InstituicaoCurso.qt_mat_curso_tec,
        )
        .join(InstituicaoEnsino, InstituicaoEnsino.id == InstituicaoCurso.id_instituicao)
        .join(Curso, Curso.id == InstituicaoCurso.id_curso)
        .where(
            InstituicaoCurso.ativo == 1,
            InstituicaoEnsino.ativo == 1,
            Curso.ativo == 1,
        )
    )


class InstituicaoCursoRepository:

    @staticmethod
    def _dados_curso(data):
        return {campo: data[campo] for campo in CAMPOS_CURSO}

    @staticmethod
    def _get_vinculo_ativo(id_instituicao, id_vinculo):
        stmt = select(InstituicaoCurso).where(
            InstituicaoCurso.id == id_vinculo,
            InstituicaoCurso.id_instituicao == id_instituicao,
            InstituicaoCurso.ativo == 1,
        )
        return db.session.scalar(stmt)

    def instituicao_ativa(self, id_instituicao):
        stmt = select(InstituicaoEnsino.id).where(
            InstituicaoEnsino.id == id_instituicao,
            InstituicaoEnsino.ativo == 1,
        )
        return db.session.scalar(stmt) is not None

    def get_cursos_instituicao(self, id_instituicao):
        stmt = (
            consulta_cursos_instituicao()
            .where(InstituicaoCurso.id_instituicao == id_instituicao)
            .order_by(Curso.no_curso_educ_profissional)
        )
        return [dict(row) for row in db.session.execute(stmt).mappings().all()]

    def get_curso_vinculado(self, id_instituicao, id_vinculo):
        stmt = consulta_cursos_instituicao().where(
            InstituicaoCurso.id_instituicao == id_instituicao,
            InstituicaoCurso.id == id_vinculo,
        )
        row = db.session.execute(stmt).mappings().first()
        return dict(row) if row is not None else None

    def post_curso_instituicao(self, id_instituicao, data):
        try:
            if not self.instituicao_ativa(id_instituicao):
                return None

            curso = db.session.scalar(
                select(Curso).where(
                    Curso.co_curso_educ_profissional
                    == data["co_curso_educ_profissional"]
                )
            )
            if curso is None:
                curso = Curso(
                    **self._dados_curso(data),
                    ativo=1,
                )
                db.session.add(curso)
                db.session.flush()
            elif curso.ativo != 1:
                for campo, valor in self._dados_curso(data).items():
                    setattr(curso, campo, valor)
                curso.ativo = 1

            instituicao_curso = db.session.scalar(
                select(InstituicaoCurso).where(
                    InstituicaoCurso.id_instituicao == id_instituicao,
                    InstituicaoCurso.id_curso == curso.id,
                )
            )
            if instituicao_curso is not None:
                if instituicao_curso.ativo == 1:
                    raise CursoJaVinculadoError

                instituicao_curso.ativo = 1
                instituicao_curso.qt_curso_tec = data.get("qt_curso_tec", 0)
                instituicao_curso.qt_mat_curso_tec = data.get("qt_mat_curso_tec", 0)
                db.session.commit()
                return self.get_curso_vinculado(id_instituicao, instituicao_curso.id)

            novo_vinculo = InstituicaoCurso(
                id_instituicao=id_instituicao,
                id_curso=curso.id,
                qt_curso_tec=data.get("qt_curso_tec", 0),
                qt_mat_curso_tec=data.get("qt_mat_curso_tec", 0),
                ativo=1,
            )
            db.session.add(novo_vinculo)
            db.session.commit()
            return self.get_curso_vinculado(id_instituicao, novo_vinculo.id)
        except CursoJaVinculadoError:
            db.session.rollback()
            raise
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def put_curso_instituicao(self, id_instituicao, id_vinculo, data):
        try:
            instituicao_curso = self._get_vinculo_ativo(id_instituicao, id_vinculo)
            if instituicao_curso is None or not self.instituicao_ativa(id_instituicao):
                return None

            curso = db.session.get(Curso, instituicao_curso.id_curso)
            if curso is None or curso.ativo != 1:
                return None

            for campo, valor in self._dados_curso(data).items():
                setattr(curso, campo, valor)
            if "qt_curso_tec" in data:
                instituicao_curso.qt_curso_tec = data["qt_curso_tec"]
            if "qt_mat_curso_tec" in data:
                instituicao_curso.qt_mat_curso_tec = data["qt_mat_curso_tec"]

            db.session.commit()
            return self.get_curso_vinculado(id_instituicao, id_vinculo)
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def delete_curso_instituicao(self, id_instituicao, id_vinculo):
        try:
            instituicao_curso = self._get_vinculo_ativo(id_instituicao, id_vinculo)
            if instituicao_curso is None or not self.instituicao_ativa(id_instituicao):
                return False

            instituicao_curso.ativo = 0
            db.session.commit()
            return True
        except SQLAlchemyError:
            db.session.rollback()
            raise
