CREATE TABLE IF NOT EXISTS tb_instituicao_ensino (
    id SERIAL PRIMARY KEY,
    no_entidade TEXT NOT NULL,
    co_entidade TEXT NOT NULL,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio TEXT NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL,
    qt_mat_inf INTEGER NOT NULL,
    qt_mat_fund INTEGER NOT NULL,
    qt_mat_med INTEGER NOT NULL,
    qt_mat_prof INTEGER NOT NULL,
    qt_mat_eja INTEGER NOT NULL,
    qt_mat_esp INTEGER NOT NULL,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo INTEGER NOT NULL DEFAULT 1
);

-- entidade associativa para relacionar cursos e instituições de ensinow
CREATE TABLE IF NOT EXISTS tb_instituicao_curso (
    id SERIAL PRIMARY KEY,
    id_instituicao INTEGER NOT NULL,
    id_curso INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,

    qt_curso_tec INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_iftp INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_iftp INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_iftp_mt INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_iftp_mt INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_iftp_otme INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_iftp_otme INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_iftp_oe INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_iftp_oe INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_nm INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_nm INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_conc INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_conc INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_subs INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_subs INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_iftp_ct INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_iftp_ct INTEGER NOT NULL DEFAULT 0,
    qt_curso_tec_eja INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec_eja INTEGER NOT NULL DEFAULT 0,

    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo INTEGER NOT NULL DEFAULT 1
);