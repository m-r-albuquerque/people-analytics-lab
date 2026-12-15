# people-analytics-lab

Reconstruo, com dados sintéticos e stack moderno, o sistema de employee listening e workforce analytics que operei por 17 anos em uma empresa global de contact center: pesquisas de clima e satisfação em escala, análise de desligamentos por safra, scoring de risco, planejamento de contratação por localidade, estrutura de metas e bônus — tudo sobre uma única empresa fictícia, com os mesmos campi, operações e modos de trabalho em todas as fases.

## English summary
I rebuild, with synthetic data and a modern stack, the employee listening and workforce analytics system I operated for 17 years: large-scale engagement surveys, cohort-based attrition analysis, risk scoring, location planning, and a goals-and-bonus control system — all for a single fictional company, with the same campuses, operations and work modes across every phase. All data is synthetic.

## Fases
1. Pipeline SQL de survey: raw → staging → mart, margem de erro e IC 95%, raking, supressão de células pequenas, checklist LGPD.
2. Coortes em Python/pandas: retenção por safra, saída até 90 dias, sobrevivência (Kaplan-Meier), significância com IC 95% e tratamento de censura à direita. Leitura executiva em `docs/fase-2-leitura.md`.
3. Power BI/DAX em modelo estrela sobre os marts.
4. Scoring refeito com validação temporal, calibração, auditoria de viés e model card.
5. Geo com dados públicos: labor shed e MCDA de localidade com análise de sensibilidade.
6. Estrutura hierárquica, cascata de metas e sistema de controle de bônus com motor de regras.
7. Storytelling consolidado: as seis fases anteriores amarradas numa história única da empresa fictícia.

## Como as fases se conectam
Não são sete exercícios soltos: é um sistema só. A mesma empresa fictícia atravessa todas as fases, com banco, schemas e dicionário de dados compartilhados (`docs/dicionario-de-dados.md`). O listening da fase 1 mostra onde a experiência fragiliza; as coortes da fase 2 mostram onde o comportamento confirma; as fases seguintes transformam esse diagnóstico em painel, modelo, decisão de localidade e governança de metas — e a fase 7 conta essa história de ponta a ponta.

## Regras
- Dados 100% sintéticos ou públicos. Nenhum dado real de empresa ou pessoa.
- Cada fase termina em artefato executável e documentado.
