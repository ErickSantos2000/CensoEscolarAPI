from helpers.database import get_conn


class CursoRepository:

    # a função recebe o id da instituição, limit(quantidade de registros) e offset (quantidade de registros a pular)
    def get_all_cursos(self, id_instituicao, limit, offset):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT ic.*, c.co_curso_educ_profissional, c.no_curso_educ_profissional,
                   c.id_area_curso_profissional, c.no_area_curso_profissional
            FROM tb_instituicao_curso ic
            JOIN tb_curso c ON c.id = ic.id_curso
            WHERE ic.id_instituicao = %s AND ic.ativo = 1
            ORDER BY ic.id LIMIT %s OFFSET %s
        ''', (id_instituicao, limit, offset))

        datasets = cursor.fetchall()

        return datasets

    def count_cursos(self, id_instituicao):
        conn = get_conn()
        cursor = conn.cursor()

        # com dict_row o resultado é um dicionário, por isso o alias "total"
        cursor.execute(
            'SELECT COUNT(*) AS total FROM tb_instituicao_curso WHERE id_instituicao = %s AND ativo = 1',
            (id_instituicao,)
        )

        return cursor.fetchone()["total"]

    def get_by_id_cursos(self, id_instituicao, curso_id):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute('''
            SELECT ic.*, c.co_curso_educ_profissional, c.no_curso_educ_profissional,
                   c.id_area_curso_profissional, c.no_area_curso_profissional
            FROM tb_instituicao_curso ic
            JOIN tb_curso c ON c.id = ic.id_curso
            WHERE ic.id = %s AND ic.id_instituicao = %s AND ic.ativo = 1
        ''', (curso_id, id_instituicao))

        row = cursor.fetchone()

        return row

    def post_cursos(self, id_instituicao, data):
        conn = get_conn()
        cursor = conn.cursor()

        # insere os dados
        cursor.execute('''
            INSERT INTO tb_instituicao_curso
            (id_instituicao, id_curso, nu_ano_censo,
             qt_curso_tec, qt_mat_curso_tec, qt_curso_tec_iftp, qt_mat_curso_tec_iftp,
             qt_curso_tec_iftp_mt, qt_mat_curso_tec_iftp_mt, qt_curso_tec_iftp_otme, qt_mat_curso_tec_iftp_otme,
             qt_curso_tec_iftp_oe, qt_mat_curso_tec_iftp_oe, qt_curso_tec_nm, qt_mat_curso_tec_nm,
             qt_curso_tec_conc, qt_mat_curso_tec_conc, qt_curso_tec_subs, qt_mat_curso_tec_subs,
             qt_curso_tec_iftp_ct, qt_mat_curso_tec_iftp_ct, qt_curso_tec_eja, qt_mat_curso_tec_eja)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING *
        ''', (
            id_instituicao, data.get("id_curso"), data.get("nu_ano_censo"),
            data.get("qt_curso_tec"), data.get("qt_mat_curso_tec"),
            data.get("qt_curso_tec_iftp"), data.get("qt_mat_curso_tec_iftp"),
            data.get("qt_curso_tec_iftp_mt"), data.get("qt_mat_curso_tec_iftp_mt"),
            data.get("qt_curso_tec_iftp_otme"), data.get("qt_mat_curso_tec_iftp_otme"),
            data.get("qt_curso_tec_iftp_oe"), data.get("qt_mat_curso_tec_iftp_oe"),
            data.get("qt_curso_tec_nm"), data.get("qt_mat_curso_tec_nm"),
            data.get("qt_curso_tec_conc"), data.get("qt_mat_curso_tec_conc"),
            data.get("qt_curso_tec_subs"), data.get("qt_mat_curso_tec_subs"),
            data.get("qt_curso_tec_iftp_ct"), data.get("qt_mat_curso_tec_iftp_ct"),
            data.get("qt_curso_tec_eja"), data.get("qt_mat_curso_tec_eja")
        ))

        row = cursor.fetchone()

        conn.commit()

        return row

    def put_cursos(self, id_instituicao, curso_id, data):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE tb_instituicao_curso
            SET id_curso = %s, nu_ano_censo = %s,
                qt_curso_tec = %s, qt_mat_curso_tec = %s,
                qt_curso_tec_iftp = %s, qt_mat_curso_tec_iftp = %s,
                qt_curso_tec_iftp_mt = %s, qt_mat_curso_tec_iftp_mt = %s,
                qt_curso_tec_iftp_otme = %s, qt_mat_curso_tec_iftp_otme = %s,
                qt_curso_tec_iftp_oe = %s, qt_mat_curso_tec_iftp_oe = %s,
                qt_curso_tec_nm = %s, qt_mat_curso_tec_nm = %s,
                qt_curso_tec_conc = %s, qt_mat_curso_tec_conc = %s,
                qt_curso_tec_subs = %s, qt_mat_curso_tec_subs = %s,
                qt_curso_tec_iftp_ct = %s, qt_mat_curso_tec_iftp_ct = %s,
                qt_curso_tec_eja = %s, qt_mat_curso_tec_eja = %s
            WHERE id = %s AND id_instituicao = %s
            RETURNING *
        ''', (
            data.get("id_curso"), data.get("nu_ano_censo"),
            data.get("qt_curso_tec"), data.get("qt_mat_curso_tec"),
            data.get("qt_curso_tec_iftp"), data.get("qt_mat_curso_tec_iftp"),
            data.get("qt_curso_tec_iftp_mt"), data.get("qt_mat_curso_tec_iftp_mt"),
            data.get("qt_curso_tec_iftp_otme"), data.get("qt_mat_curso_tec_iftp_otme"),
            data.get("qt_curso_tec_iftp_oe"), data.get("qt_mat_curso_tec_iftp_oe"),
            data.get("qt_curso_tec_nm"), data.get("qt_mat_curso_tec_nm"),
            data.get("qt_curso_tec_conc"), data.get("qt_mat_curso_tec_conc"),
            data.get("qt_curso_tec_subs"), data.get("qt_mat_curso_tec_subs"),
            data.get("qt_curso_tec_iftp_ct"), data.get("qt_mat_curso_tec_iftp_ct"),
            data.get("qt_curso_tec_eja"), data.get("qt_mat_curso_tec_eja"),
            curso_id, id_instituicao
        ))

        row = cursor.fetchone()

        # só confirma a transação se encontrou o registro
        if row is not None:
            conn.commit()

        return row

    def delete_cursos(self, id_instituicao, curso_id):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE tb_instituicao_curso SET ativo = 0
            WHERE id = %s AND id_instituicao = %s AND ativo = 1
            RETURNING id, id_curso, ativo ''', (curso_id, id_instituicao))

        row = cursor.fetchone()

        # só confirma a transação se encontrou o registro
        if row is not None:
            conn.commit()

        return row