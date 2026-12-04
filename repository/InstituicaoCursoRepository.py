from doctest import set_unittest_reportflags

from helpers.database import get_conn

class InstituicaoCursoRepository:

    def instituicao_ativa(self, id_instituicao):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT id
            FROM tb_instituicao_ensino
            WHERE id = %s
              AND ativo = 1
            """,
            (id_instituicao,),
        )

        return cursor.fetchone() is not None


    def get_cursos_instituicao(self, id_instituicao):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT ic.id AS id_vinculo,
                   ic.id_instituicao,
                   ie.nu_ano_censo,
                   ic.id_curso,
                   c.co_curso_educ_profissional,
                   c.no_curso_educ_profissional,
                   c.id_area_curso_profissional,
                   c.no_area_curso_profissional,
                   ic.qt_curso_tec,
                   ic.qt_mat_curso_tec
            FROM tb_instituicao_curso AS ic
                     JOIN tb_instituicao_ensino AS ie
                          ON ie.id = ic.id_instituicao
                     JOIN tb_curso AS c
                          ON c.id = ic.id_curso
            WHERE ic.id_instituicao = %s
              AND ie.ativo = 1
              AND ic.ativo = 1
              AND c.ativo = 1
            ORDER BY c.no_curso_educ_profissional
            """,
            (id_instituicao,),
        )

        datasets = cursor.fetchall()

        return datasets
