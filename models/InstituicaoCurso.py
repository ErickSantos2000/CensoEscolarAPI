from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class InstituicaoCurso(db.Model):
    __tablename__ = "tb_instituicao_curso"
    __table_args__ = (
        UniqueConstraint("id_instituicao", "id_curso", name="uq_ic_instituicao_curso"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_instituicao: Mapped[int] = mapped_column(
        Integer, ForeignKey("tb_instituicao_ensino.id"), nullable=False
    )
    id_curso: Mapped[int] = mapped_column(
        Integer, ForeignKey("tb_curso.id"), nullable=False
    )
    qt_curso_tec: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_curso_tec: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )
    ativo: Mapped[int] = mapped_column(Integer, nullable=False, default=1, server_default="1")