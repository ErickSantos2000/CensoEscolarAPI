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

-- Cursos (dados que se repetem no CSV, sem duplicação)
CREATE TABLE IF NOT EXISTS tb_curso (
    id SERIAL PRIMARY KEY,
    co_curso_educ_profissional INTEGER NOT NULL UNIQUE,
    no_curso_educ_profissional TEXT NOT NULL,
    id_area_curso_profissional INTEGER NOT NULL,
    no_area_curso_profissional TEXT NOT NULL,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo INTEGER NOT NULL DEFAULT 1
);

-- Entidade associativa (muitos para muitos)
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
    ativo INTEGER NOT NULL DEFAULT 1,

    CONSTRAINT fk_ic_instituicao
        FOREIGN KEY (id_instituicao) REFERENCES tb_instituicao_ensino (id),
    CONSTRAINT fk_ic_curso
        FOREIGN KEY (id_curso) REFERENCES tb_curso (id),
    CONSTRAINT uq_ic_instituicao_curso_ano
        UNIQUE (id_instituicao, id_curso, nu_ano_censo)
);

-- Índices nas chaves estrangeiras (o UNIQUE acima já cobre id_instituicao)
CREATE INDEX IF NOT EXISTS idx_ic_curso ON tb_instituicao_curso (id_curso);