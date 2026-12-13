-- Fase 1: supressão de células pequenas
-- Regra: recorte com menos de 30 respondentes não exibe resultado.

SELECT
    campus,
    operacao,
    modo_trabalho,
    COUNT(*) AS respondentes,
    CASE
        WHEN COUNT(*) < 30 THEN NULL
        ELSE ROUND(AVG(nota_bem_estar), 2)
    END AS media_bem_estar,
    CASE
        WHEN COUNT(*) < 30 THEN 'suprimido'
        ELSE 'publicado'
    END AS status
FROM staging.respondentes
GROUP BY campus, operacao, modo_trabalho
ORDER BY respondentes ASC;
