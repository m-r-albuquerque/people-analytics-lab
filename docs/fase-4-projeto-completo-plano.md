# Fase 4 aprofundada — projeto completo de combate à propensão ao turnover em 90 dias

> **Registro de desenho, executado.** Plano do aprofundamento da fase 4, mantido como registro histórico; as etapas foram executadas e os resultados estão em `docs/fase-4-leitura.md`, com as apresentações de operações e técnica em `docs/`.

## Briefing simulado

A diretoria geral de operações incumbiu a área de criar um modelo
preditivo de propensão ao turnover em 90 dias, porque o custo de
reposição está acima do orçamento e espremendo as margens.
Entregável: estrutura de direcionamento para ações de recrutamento,
treinamento e gestão direta de operações, para reduzir ao máximo o
turnover em 90 dias.

## Públicos e entregas

1. Operações (recrutamento, treinamento, gestão direta):
   apresentação didática de análise e resultados, com estrutura de
   ações por faixa de risco e por recorte campus × modo.
2. Técnico / diretoria de tecnologia e dados: apresentação de
   método, validação, calibração, auditoria de viés, model card e
   desenho de implantação com grupo de controle.

## Etapas do desenho

1. Comparação de modelos: regressão logística (principal,
   explicável) vs. gradient boosting (régua), mesmo corte temporal,
   AUC, calibração e lift lado a lado.
2. Análise diagnóstica para stakeholders: onde a saída precoce se
   concentra, custo de reposição por campus e modo, o que o score
   enxerga e o que não enxerga.
3. Estrutura de direcionamento: faixas de risco dentro de cada
   recorte, ações por área (recrutamento, treinamento, gestão),
   grupo de controle de 20% sem exibição do score para medir
   efeito, métricas de acompanhamento.
4. Apresentações: operações (didática, visual) e técnica
   (método e governança), padrão visual do portfólio.
5. Leitura executiva e fechamento da fase no repositório.
