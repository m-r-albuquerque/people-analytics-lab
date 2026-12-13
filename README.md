# people-analytics-lab

Reconstruo, com dados sintéticos e stack moderno, o sistema de employee listening e workforce analytics que operei por 17 anos em uma empresa global de contact center: pesquisas de clima e satisfação em escala, análise de desligamentos por safra, scoring de risco e planejamento de contratação por localidade.

## English summary
I rebuild, with synthetic data and a modern stack, the employee listening and workforce analytics system I operated for 17 years: large-scale engagement surveys, cohort-based attrition analysis, risk scoring and location planning. All data is synthetic.

## Fases
1. Pipeline SQL de survey: raw → staging → mart, margem de erro e IC 95%, raking, supressão de células pequenas, checklist LGPD.
2. Coortes em Python/pandas: retenção por safra, saída até 90 dias, sobrevivência e significância.
3. Power BI/DAX em modelo estrela sobre os marts.
4. Scoring refeito com validação temporal, calibração, auditoria de viés e model card.

## Regras
- Dados 100% sintéticos ou públicos. Nenhum dado real de empresa ou pessoa.
- Cada fase termina em artefato executável e documentado.
