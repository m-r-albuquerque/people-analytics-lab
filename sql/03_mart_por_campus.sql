-- Fase 1: mart por campus com margem de erro e IC 95%
-- % favorável = notas 4 e 5. Margem de erro para proporção:
-- 1,96 * sqrt(p * (1 - p) / n)

DROP TABLE IF EXISTS mart.por_campus;

CREATE TABLE mart.por_campus AS
SELECT
    campus,
    COUNT(*) AS respondentes,
    ROUND(AVG(nota_bem_estar), 2) AS media_bem_estar,
    ROUND(AVG(nota_pertencimento), 2) AS media_pertencimento,
    ROUND(100.0 * AVG(CASE WHEN nota_bem_estar >= 4 THEN 1 ELSE 0 END), 1) AS pct_favoravel_bem_estar,
    ROUND(100 * 1.96 * SQRT(
        AVG(CASE WHEN nota_bem_estar >= 4 THEN 1.0 ELSE 0 END)
        * (1 - AVG(CASE WHEN nota_bem_estar >= 4 THEN 1.0 ELSE 0 END))
        / COUNT(*)
    ), 1) AS margem_erro_pp
FROM staging.respondentes
GROUP BY campus
ORDER BY campus;

SELECT * FROM mart.por_campus;
