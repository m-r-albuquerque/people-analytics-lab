-- Fase 3: marts em modelo estrela para o Power BI
-- Duas fatos (admissões e respondentes) e dimensões conformadas.
-- A censura à direita da fase 2 vira flag na fato: janela_completa_N
-- só é verdadeira quando a admissão teve N dias de observação até o corte.

-- Corte de observação da base sintética (FIM do gerador)
-- admissões vão até 2025-12-31; janela de 90 dias completa exige
-- data_admissao <= 2025-10-02.

-- A fase 2 trabalhou em pandas; as admissões ainda não estão no banco.
CREATE TABLE IF NOT EXISTS staging.admissoes (
    id_funcionario    INT PRIMARY KEY,
    data_admissao     DATE NOT NULL,
    data_desligamento DATE,
    campus            TEXT NOT NULL,
    operacao          TEXT NOT NULL,
    modo_trabalho     TEXT NOT NULL,
    escolaridade      TEXT,
    salario_entrada   NUMERIC(10,2)
);
-- Carga (rodar no psql, da raiz do projeto):
-- \copy staging.admissoes FROM 'dados/admissoes.csv' CSV HEADER

DROP TABLE IF EXISTS mart.fato_admissoes;
CREATE TABLE mart.fato_admissoes AS
SELECT
    id_funcionario,
    data_admissao,
    data_desligamento,
    campus,
    operacao,
    INITCAP(modo_trabalho) AS modo_trabalho,
    escolaridade,
    salario_entrada,
    CASE
        WHEN salario_entrada <= 1900 THEN 'Até R$ 1.900'
        WHEN salario_entrada <= 2500 THEN 'R$ 1.901–2.500'
        ELSE 'Acima de R$ 2.500'
    END AS faixa_salarial,
    CASE WHEN data_desligamento IS NOT NULL
         THEN data_desligamento - data_admissao END AS dias_ate_saida,
    data_admissao + 30  <= DATE '2025-12-31' AS janela_completa_30,
    data_admissao + 60  <= DATE '2025-12-31' AS janela_completa_60,
    data_admissao + 90  <= DATE '2025-12-31' AS janela_completa_90,
    data_admissao + 180 <= DATE '2025-12-31' AS janela_completa_180
FROM staging.admissoes;

DROP TABLE IF EXISTS mart.fato_respondentes;
CREATE TABLE mart.fato_respondentes AS
SELECT
    id_respondente,
    campus,
    operacao,
    INITCAP(modo_trabalho) AS modo_trabalho,  -- fase 1 veio minúsculo
    tempo_casa_meses,
    nota_lideranca,
    nota_reconhecimento,
    nota_desenvolvimento,
    nota_bem_estar,
    nota_pertencimento
FROM staging.respondentes;

-- Dimensões conformadas (valores únicos das duas fatos)
DROP TABLE IF EXISTS mart.dim_campus;
CREATE TABLE mart.dim_campus AS
SELECT DISTINCT campus FROM (
    SELECT campus FROM mart.fato_admissoes
    UNION SELECT campus FROM mart.fato_respondentes
) c ORDER BY campus;

DROP TABLE IF EXISTS mart.dim_modo_trabalho;
CREATE TABLE mart.dim_modo_trabalho AS
SELECT DISTINCT modo_trabalho FROM (
    SELECT modo_trabalho FROM mart.fato_admissoes
    UNION SELECT modo_trabalho FROM mart.fato_respondentes
) m ORDER BY modo_trabalho;

DROP TABLE IF EXISTS mart.dim_operacao;
CREATE TABLE mart.dim_operacao AS
SELECT DISTINCT operacao FROM (
    SELECT operacao FROM mart.fato_admissoes
    UNION SELECT operacao FROM mart.fato_respondentes
) o ORDER BY operacao;

-- Conferência: tem de bater com docs/fase-2-leitura.md
-- presencial 28,6% | remoto 19,9% | Natal 28,2% | São Paulo 22,8%
SELECT
    modo_trabalho,
    COUNT(*) FILTER (WHERE janela_completa_90) AS base_90,
    ROUND(100.0 * COUNT(*) FILTER (
        WHERE janela_completa_90 AND dias_ate_saida <= 90)
        / COUNT(*) FILTER (WHERE janela_completa_90), 1) AS saida_ate_90_pct
FROM mart.fato_admissoes
GROUP BY modo_trabalho
ORDER BY modo_trabalho;
