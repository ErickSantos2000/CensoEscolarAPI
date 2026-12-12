from datetime import datetime

from sqlalchemy import CHAR, DateTime, Integer, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class InstituicaoEnsino(db.Model):
    __tablename__ = "tb_instituicao_ensino"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    no_entidade: Mapped[str] = mapped_column(Text, nullable=False)
    co_entidade: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    no_uf: Mapped[str] = mapped_column(Text, nullable=False)
    sg_uf: Mapped[str] = mapped_column(CHAR(2), nullable=False)
    co_uf: Mapped[int] = mapped_column(Integer, nullable=False)
    no_municipio: Mapped[str] = mapped_column(Text, nullable=False)
    co_municipio: Mapped[int] = mapped_column(Integer, nullable=False)
    nu_ano_censo: Mapped[int] = mapped_column(Integer, nullable=False)
    qt_mat_bas: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_inf: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_fund: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_med: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_prof: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_eja: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    qt_mat_esp: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )
    ativo: Mapped[int] = mapped_column(Integer, nullable=False, default=1, server_default="1")