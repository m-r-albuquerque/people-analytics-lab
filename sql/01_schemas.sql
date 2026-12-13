-- Fase 1: schemas do pipeline de survey
-- raw: dado como chegou | staging: limpo e tipado | mart: pronto para análise

CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS mart;

CREATE TABLE IF NOT EXISTS raw.respondentes (
    id_respondente   TEXT,
    campus           TEXT,
    operacao         TEXT,
    modo_trabalho    TEXT,
    tempo_casa_meses TEXT,
    nota_lideranca   TEXT,
    nota_reconhecimento TEXT,
    nota_desenvolvimento TEXT,
    nota_bem_estar   TEXT,
    nota_pertencimento TEXT
);

CREATE TABLE IF NOT EXISTS staging.respondentes (
    id_respondente   TEXT PRIMARY KEY,
    campus           TEXT NOT NULL,
    operacao         TEXT NOT NULL,
    modo_trabalho    TEXT NOT NULL,
    tempo_casa_meses INT  NOT NULL,
    nota_lideranca   INT  NOT NULL CHECK (nota_lideranca BETWEEN 1 AND 5),
    nota_reconhecimento INT NOT NULL CHECK (nota_reconhecimento BETWEEN 1 AND 5),
    nota_desenvolvimento INT NOT NULL CHECK (nota_desenvolvimento BETWEEN 1 AND 5),
    nota_bem_estar   INT  NOT NULL CHECK (nota_bem_estar BETWEEN 1 AND 5),
    nota_pertencimento INT NOT NULL CHECK (nota_pertencimento BETWEEN 1 AND 5)
);
