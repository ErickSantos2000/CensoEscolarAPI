from psycopg.errors import UniqueViolation

from helpers.database import get_conn


class InstituicaoEnsinoRepository:

    # a função recebe limit(quantidade de registros) e offset (quantidade de registros a pular)
    def get_all_instituicoes(self, limit, offset):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            'SELECT * FROM tb_instituicao_ensino WHERE ativo = 1 ORDER BY id LIMIT %s OFFSET %s',
            (limit, offset)
        )

        datasets = cursor.fetchall()

        return datasets

    def count_instituicoes(self):
        conn = get_conn()
        cursor = conn.cursor()

        # com dict_row o resultado é um dicionário, por isso o alias "total"
        cursor.execute('SELECT COUNT(*) AS total FROM tb_instituicao_ensino WHERE ativo = 1')

        return cursor.fetchone()["total"]

    def get_by_id_instituicoes(self, id):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            'SELECT * FROM tb_instituicao_ensino WHERE id = %s AND ativo = 1',
            (id,)
        )

        row = cursor.fetchone()

        return row

    def get_by_co_entidade_instituicoes(self, co_entidade):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT *
            FROM tb_instituicao_ensino
            WHERE co_entidade = %s AND ativo = 1
            """,
            (co_entidade,),
        )

        return cursor.fetchone()

    def post_instituicoes(self, data):
        conn = get_conn()
        cursor = conn.cursor()

        # insere os dados
        try:
            cursor.execute('''
                INSERT INTO tb_instituicao_ensino
                (no_entidade, co_entidade, no_uf, sg_uf, co_uf, no_municipio, co_municipio,
                 nu_ano_censo, qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med, qt_mat_prof, qt_mat_eja, qt_mat_esp)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                RETURNING *
            ''', (
                data.get("no_entidade"), data.get("co_entidade"), data.get("no_uf"),
                data.get("sg_uf"), data.get("co_uf"), data.get("no_municipio"),
                data.get("co_municipio"), data.get("nu_ano_censo"), data.get("qt_mat_bas"),
                data.get("qt_mat_inf"), data.get("qt_mat_fund"), data.get("qt_mat_med"),
                data.get("qt_mat_prof"), data.get("qt_mat_eja"), data.get("qt_mat_esp")
            ))
        except UniqueViolation:
            conn.rollback()
            raise

        row = cursor.fetchone()

        conn.commit()

        return row

    def put_instituicoes(self, id, data):
        conn = get_conn()
        cursor = conn.cursor()

        try:
            cursor.execute('''
                UPDATE tb_instituicao_ensino
                SET no_entidade = %s, co_entidade = %s, no_uf = %s, sg_uf = %s, co_uf = %s,
                    no_municipio = %s, co_municipio = %s, nu_ano_censo = %s, qt_mat_bas = %s,
                    qt_mat_inf = %s, qt_mat_fund = %s, qt_mat_med = %s, qt_mat_prof = %s,
                    qt_mat_eja = %s, qt_mat_esp = %s
                WHERE id = %s
                RETURNING *
            ''', (
                data.get("no_entidade"), data.get("co_entidade"), data.get("no_uf"),
                data.get("sg_uf"), data.get("co_uf"), data.get("no_municipio"),
                data.get("co_municipio"), data.get("nu_ano_censo"), data.get("qt_mat_bas"),
                data.get("qt_mat_inf"), data.get("qt_mat_fund"), data.get("qt_mat_med"),
                data.get("qt_mat_prof"), data.get("qt_mat_eja"), data.get("qt_mat_esp"),
                id
            ))
        except UniqueViolation:
            conn.rollback()
            raise

        row = cursor.fetchone()

        # só confirma a transação se encontrou o registro
        if row is not None:
            conn.commit()

        return row

    def delete_instituicoes(self, id):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE tb_instituicao_ensino SET ativo = 0 
            WHERE id = %s AND ativo = 1 RETURNING no_entidade, ativo ''', (id,))

        row = cursor.fetchone()

        # só confirma a transação se encontrou o registro
        if row is not None:
            conn.commit()

        return row