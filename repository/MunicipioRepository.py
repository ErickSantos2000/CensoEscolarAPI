from sqlalchemy import func, select

from helpers.database import db
from models.InstituicaoEnsino import InstituicaoEnsino


class MunicipioRepository:

    # RF04: agrega escolas ativas e matrículas básicas pelo código do município.
    def get_resumo(self, co_municipio):
        stmt = select(
            func.count(InstituicaoEnsino.id).label("qt_instituicao_ensino"),
            func.coalesce(func.sum(InstituicaoEnsino.qt_mat_bas), 0).label(
                "qt_matricula"
            ),
        ).where(
            InstituicaoEnsino.co_municipio == co_municipio,
            InstituicaoEnsino.ativo == 1,
        )
        return dict(db.session.execute(stmt).mappings().one())