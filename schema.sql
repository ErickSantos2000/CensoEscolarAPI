CREATE TABLE IF NOT EXISTS tb_instituicao_ensino (
    id SERIAL PRIMARY KEY,
    no_entidade TEXT NOT NULL,
    co_entidade TEXT NOT NULL UNIQUE,
    no_uf TEXT NOT NULL,
    sg_uf TEXT NOT NULL,
    co_uf INTEGER NOT NULL,
    no_municipio TEXT NOT NULL,
    co_municipio INTEGER NOT NULL,
    nu_ano_censo INTEGER NOT NULL,
    qt_mat_bas INTEGER NOT NULL DEFAULT 0,
    qt_mat_inf INTEGER NOT NULL DEFAULT 0,
    qt_mat_fund INTEGER NOT NULL DEFAULT 0,
    qt_mat_med INTEGER NOT NULL DEFAULT 0,
    qt_mat_prof INTEGER NOT NULL DEFAULT 0,
    qt_mat_eja INTEGER NOT NULL DEFAULT 0,
    qt_mat_esp INTEGER NOT NULL DEFAULT 0,
    in_internet BOOLEAN NOT NULL DEFAULT FALSE,
    in_biblioteca BOOLEAN NOT NULL DEFAULT FALSE,
    in_lab_informatica BOOLEAN NOT NULL DEFAULT FALSE,
    in_quadra BOOLEAN NOT NULL DEFAULT FALSE,
    in_acessibilidade BOOLEAN NOT NULL DEFAULT FALSE,
    in_agua_potavel BOOLEAN NOT NULL DEFAULT FALSE,
    in_esgoto BOOLEAN NOT NULL DEFAULT FALSE,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo INTEGER NOT NULL DEFAULT 1
);

ALTER TABLE tb_instituicao_ensino
    ADD COLUMN IF NOT EXISTS in_internet BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS in_biblioteca BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS in_lab_informatica BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS in_quadra BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS in_acessibilidade BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS in_agua_potavel BOOLEAN NOT NULL DEFAULT FALSE,
    ADD COLUMN IF NOT EXISTS in_esgoto BOOLEAN NOT NULL DEFAULT FALSE;

CREATE TABLE IF NOT EXISTS tb_curso (
    id SERIAL PRIMARY KEY,
    co_curso_educ_profissional INTEGER NOT NULL UNIQUE,
    no_curso_educ_profissional TEXT NOT NULL,
    id_area_curso_profissional INTEGER NOT NULL,
    no_area_curso_profissional TEXT NOT NULL,
    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS tb_instituicao_curso (
    id SERIAL PRIMARY KEY,

    -- chaves estrangeiras
    id_instituicao INTEGER NOT NULL,
    id_curso INTEGER NOT NULL,

    -- campos para quantidade de cursos
    qt_curso_tec INTEGER NOT NULL DEFAULT 0,
    qt_mat_curso_tec INTEGER NOT NULL DEFAULT 0,

    created TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    ativo INTEGER NOT NULL DEFAULT 1,
    CONSTRAINT fk_ic_instituicao FOREIGN KEY (id_instituicao) REFERENCES tb_instituicao_ensino (id),
    CONSTRAINT fk_ic_curso FOREIGN KEY (id_curso) REFERENCES tb_curso (id),
    CONSTRAINT uq_ic_instituicao_curso UNIQUE (id_instituicao, id_curso)
);

CREATE INDEX IF NOT EXISTS idx_ic_curso ON tb_instituicao_curso (id_curso);