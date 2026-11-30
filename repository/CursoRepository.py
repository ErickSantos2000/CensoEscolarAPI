from helpers.database import get_conn


class CursoRepository:

    def getByIdInstituicao(self, id_instituicao):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            '''
            SELECT 1
            FROM tb_instituicao_ensino
            WHERE id = %s AND ativo = 1
            ''',
            (id_instituicao,)
        )

        return cursor.fetchone()

    def getAllCursos(self, id_instituicao, limite, offset):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            '''
            SELECT *
            FROM tb_instituicao_curso
            WHERE id_instituicao = %s AND ativo = 1
            ORDER BY id_curso, nu_ano_censo, id
            LIMIT %s OFFSET %s
            ''',
            (id_instituicao, limite, offset)
        )

        datasets = cursor.fetchall()

        return datasets

    def countCursos(self, id_instituicao):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            '''
            SELECT COUNT(*) AS total
            FROM tb_instituicao_curso
            WHERE id_instituicao = %s AND ativo = 1
            ''',
            (id_instituicao,)
        )

        return cursor.fetchone()["total"]

    def getByIdCurso(self, id_instituicao, id):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            '''
            SELECT *
            FROM tb_instituicao_curso
            WHERE id_instituicao = %s AND id = %s AND ativo = 1
            ''',
            (id_instituicao, id)
        )

        return cursor.fetchone()

    def postCurso(self, id_instituicao, data):
        conn = get_conn()
        cursor = conn.cursor()

        campos = (
            "id_curso", "nu_ano_censo",
            "qt_curso_tec", "qt_mat_curso_tec",
            "qt_curso_tec_iftp", "qt_mat_curso_tec_iftp",
            "qt_curso_tec_iftp_mt", "qt_mat_curso_tec_iftp_mt",
            "qt_curso_tec_iftp_otme", "qt_mat_curso_tec_iftp_otme",
            "qt_curso_tec_iftp_oe", "qt_mat_curso_tec_iftp_oe",
            "qt_curso_tec_nm", "qt_mat_curso_tec_nm",
            "qt_curso_tec_conc", "qt_mat_curso_tec_conc",
            "qt_curso_tec_subs", "qt_mat_curso_tec_subs",
            "qt_curso_tec_iftp_ct", "qt_mat_curso_tec_iftp_ct",
            "qt_curso_tec_eja", "qt_mat_curso_tec_eja"
        )
        valores = [data[campo] for campo in campos]

        cursor.execute(
            '''
            INSERT INTO tb_instituicao_curso (
                id_instituicao, id_curso, nu_ano_censo,
                qt_curso_tec, qt_mat_curso_tec,
                qt_curso_tec_iftp, qt_mat_curso_tec_iftp,
                qt_curso_tec_iftp_mt, qt_mat_curso_tec_iftp_mt,
                qt_curso_tec_iftp_otme, qt_mat_curso_tec_iftp_otme,
                qt_curso_tec_iftp_oe, qt_mat_curso_tec_iftp_oe,
                qt_curso_tec_nm, qt_mat_curso_tec_nm,
                qt_curso_tec_conc, qt_mat_curso_tec_conc,
                qt_curso_tec_subs, qt_mat_curso_tec_subs,
                qt_curso_tec_iftp_ct, qt_mat_curso_tec_iftp_ct,
                qt_curso_tec_eja, qt_mat_curso_tec_eja
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            RETURNING *
            ''',
            (id_instituicao, *valores)
        )

        row = cursor.fetchone()
        conn.commit()
        return row

    def putCurso(self, id_instituicao, id, data):
        conn = get_conn()
        cursor = conn.cursor()

        campos = (
            "id_curso", "nu_ano_censo",
            "qt_curso_tec", "qt_mat_curso_tec",
            "qt_curso_tec_iftp", "qt_mat_curso_tec_iftp",
            "qt_curso_tec_iftp_mt", "qt_mat_curso_tec_iftp_mt",
            "qt_curso_tec_iftp_otme", "qt_mat_curso_tec_iftp_otme",
            "qt_curso_tec_iftp_oe", "qt_mat_curso_tec_iftp_oe",
            "qt_curso_tec_nm", "qt_mat_curso_tec_nm",
            "qt_curso_tec_conc", "qt_mat_curso_tec_conc",
            "qt_curso_tec_subs", "qt_mat_curso_tec_subs",
            "qt_curso_tec_iftp_ct", "qt_mat_curso_tec_iftp_ct",
            "qt_curso_tec_eja", "qt_mat_curso_tec_eja"
        )
        assignments = ", ".join(f"{campo} = %s" for campo in campos)
        valores = [data[campo] for campo in campos]

        cursor.execute(
            f'''
            UPDATE tb_instituicao_curso
            SET {assignments}
            WHERE id_instituicao = %s AND id = %s AND ativo = 1
            RETURNING *
            ''',
            (*valores, id_instituicao, id)
        )

        row = cursor.fetchone()
        if row is not None:
            conn.commit()
        return row

    def deleteCurso(self, id_instituicao, id):
        conn = get_conn()
        cursor = conn.cursor()

        cursor.execute(
            '''
            UPDATE tb_instituicao_curso
            SET ativo = 0
            WHERE id_instituicao = %s AND id = %s AND ativo = 1
            RETURNING *
            ''',
            (id_instituicao, id)
        )

        row = cursor.fetchone()
        if row is not None:
            conn.commit()
        return row
