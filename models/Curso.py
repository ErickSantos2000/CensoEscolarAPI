from datetime import datetime

from sqlalchemy import DateTime, Integer, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from helpers.database import db


class Curso(db.Model):
    __tablename__ = "tb_curso"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    co_curso_educ_profissional: Mapped[int] = mapped_column(Integer, nullable=False, unique=True)
    no_curso_educ_profissional: Mapped[str] = mapped_column(Text, nullable=False)
    id_area_curso_profissional: Mapped[int] = mapped_column(Integer, nullable=False)
    no_area_curso_profissional: Mapped[str] = mapped_column(Text, nullable=False)
    created: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )
    ativo: Mapped[int] = mapped_column(Integer, nullable=False, default=1, server_default="1")