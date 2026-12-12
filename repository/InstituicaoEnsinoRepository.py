from sqlalchemy import func, select
from sqlalchemy.exc import SQLAlchemyError

from helpers.database import db
from models.InstituicaoEnsino import InstituicaoEnsino


CAMPOS_EDITAVEIS = (
    "no_entidade", "co_entidade", "no_uf", "sg_uf", "co_uf", "no_municipio",
    "co_municipio", "nu_ano_censo", "qt_mat_bas", "qt_mat_inf", "qt_mat_fund",
    "qt_mat_med", "qt_mat_prof", "qt_mat_eja", "qt_mat_esp"
)


class InstituicaoEnsinoRepository:

    def get_all_instituicoes(self, limit, offset):
        stmt = (
            select(InstituicaoEnsino)
            .where(InstituicaoEnsino.ativo == 1)
            .order_by(InstituicaoEnsino.id)
            .limit(limit)
            .offset(offset)
        )
        return db.session.scalars(stmt).all()

    def count_instituicoes(self):
        stmt = select(func.count(InstituicaoEnsino.id)).where(InstituicaoEnsino.ativo == 1)
        return db.session.scalar(stmt) or 0

    def get_by_id_instituicoes(self, id):
        stmt = select(InstituicaoEnsino).where(
            InstituicaoEnsino.id == id,
            InstituicaoEnsino.ativo == 1,
        )
        return db.session.scalars(stmt).first()

    def get_by_co_entidade_instituicoes(self, co_entidade):
        stmt = select(InstituicaoEnsino).where(
            InstituicaoEnsino.co_entidade == co_entidade,
            InstituicaoEnsino.ativo == 1,
        )
        return db.session.scalars(stmt).first()

    def post_instituicoes(self, data):
        try:
            instituicao = InstituicaoEnsino(**{**data, "ativo": 1})
            db.session.add(instituicao)
            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def put_instituicoes(self, id, data):
        try:
            instituicao = self.get_by_id_instituicoes(id)
            if instituicao is None:
                return None

            for campo in CAMPOS_EDITAVEIS:
                setattr(instituicao, campo, data[campo])

            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise

    def delete_instituicoes(self, id):
        try:
            instituicao = self.get_by_id_instituicoes(id)
            if instituicao is None:
                return None

            instituicao.ativo = 0
            db.session.commit()
            return instituicao
        except SQLAlchemyError:
            db.session.rollback()
            raise