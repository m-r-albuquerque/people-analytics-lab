-- Fase 1: carga raw -> staging + conferências
-- Pré-requisito: dados/respondentes.csv já importado em raw.respondentes
-- (6.000 linhas), com o cabeçalho alinhado aos nomes de 01_schemas.sql
-- (nota_lideranca, nota_bem_estar, sem acento nem hífen).

BEGIN;

TRUNCATE staging.respondentes;

INSERT INTO staging.respondentes (
    id_respondente,
    campus,
    operacao,
    modo_trabalho,
    tempo_casa_meses,
    nota_lideranca,
    nota_reconhecimento,
    nota_desenvolvimento,
    nota_bem_estar,
    nota_pertencimento
)
SELECT
    TRIM(id_respondente),
    TRIM(campus),
    TRIM(operacao),
    TRIM(modo_trabalho),
    tempo_casa_meses::INT,
    nota_lideranca::INT,
    nota_reconhecimento::INT,
    nota_desenvolvimento::INT,
    nota_bem_estar::INT,
    nota_pertencimento::INT
FROM raw.respondentes;

COMMIT;

-- Conferências (esperado: raw = 6000, staging = 6000, duplicados = 0)
SELECT 'raw' AS camada, COUNT(*) AS linhas FROM raw.respondentes
UNION ALL
SELECT 'staging', COUNT(*) FROM staging.respondentes;

SELECT COUNT(*) AS ids_duplicados
FROM (
    SELECT id_respondente
    FROM raw.respondentes
    GROUP BY id_respondente
    HAVING COUNT(*) > 1
) AS dup;

-- Primeira leitura: respondentes e média geral por campus
SELECT
    campus,
    COUNT(*) AS respondentes,
    ROUND(AVG(nota_bem_estar), 2) AS media_bem_estar,
    ROUND(AVG(nota_pertencimento), 2) AS media_pertencimento
FROM staging.respondentes
GROUP BY campus
ORDER BY respondentes DESC;
