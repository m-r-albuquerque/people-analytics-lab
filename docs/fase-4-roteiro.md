# Fase 4 — Scoring de propensão à saída precoce (refeito)

> **Registro de desenho.** Documento de processo da fase 4, mantido como registro histórico do desenho; resultados, aprofundamento e regra de uso vigentes estão em `docs/fase-4-leitura.md` e `docs/fase-4-model-card.md`.

## Objetivo
Reconstruir, sobre a mesma empresa fictícia das fases 1–3, a lógica do
scoring de turnover: estimar já na admissão a probabilidade de saída até
90 dias, para priorizar acompanhamento — não para barrar contratação.
É a fase que conversa direto com o OnTarget — o scoring operacional de propensão ao turnover implantado com fornecedor global em 2013–2015 —, com os cuidados que hoje
fazem parte do desenho: validação fora da amostra, grupo de controle e
auditoria de viés.

## Decisões de desenho
1. **Alvo e janela.** Saída até 90 dias, só com janela completa (a flag
   `janela_completa_90` do mart da fase 3). Quem ainda não teve 90 dias
   não entra nem como "ficou" — a censura da fase 2 continua valendo.
2. **Só informação da admissão.** Campus, modo de trabalho, operação,
   faixa salarial e demais campos conhecidos no dia 1. Nada que só se
   sabe depois (treinamento concluído, primeira avaliação, listening)
   entra como variável — isso seria vazamento e inflaria o resultado.
3. **Dois modelos, papéis diferentes.** Regressão logística como modelo
   principal, porque dá para explicar cada peso para a operação; um
   modelo de árvores (gradient boosting) só como régua de comparação.
   Se a régua não ganhar muito, fica o explicável — e essa é a leitura.
4. **Validação no tempo, não sorteio.** Treina nas safras mais antigas e
   testa nas mais recentes, como aconteceria no uso real. Métricas:
   AUC, calibração (previsto × realizado por faixa de score) e lift
   nos 20% de maior risco.
5. **Grupo de controle desenhado, não simulado como fato.** O roteiro
   deixa registrado o desenho de implantação: 20% sem exibição do score
   para medir o efeito da intervenção. Como os dados são sintéticos e
   históricos, o efeito não é estimado — o desenho é o entregável,
   igual à ressalva honesta que acompanha o claim do OnTarget (o scoring operacional da época, implantado com fornecedor).
6. **Auditoria de viés por recorte.** Taxa de sinalização e erro do
   modelo por campus e modo de trabalho, para mostrar onde o score
   concentra risco e se erra mais em algum grupo. Score alto vira
   acompanhamento reforçado, nunca veto automático.

## Passos
1. Extrair a base de modelagem do mart da fase 3 (admissões com janela
   de 90 dias completa) e conferir o alvo contra a fase 2: saída geral
   de 24,7% em 90 dias, presencial 28,6% e remoto 19,9%.
2. Separar treino e teste por safra (corte temporal) e registrar o corte.
3. Treinar a regressão logística; ler os pesos e confrontar com os
   efeitos plantados que a fase 2 recuperou (modo, campus, salário).
4. Treinar o gradient boosting como régua; comparar AUC, calibração e
   lift dos dois no teste.
5. Montar a tabela de faixas de score: quantos caem em cada faixa,
   saída prevista e saída realizada — é a tela que a operação usaria.
6. Rodar a auditoria por campus e modo; registrar onde o modelo
   sinaliza mais e onde erra mais.
7. Escrever o desenho de implantação com grupo de controle de 20% e a
   regra de uso (acompanhamento, não veto).
8. Leitura executiva curta (`docs/fase-4-leitura.md`), dicionário de
   dados e README atualizados; commit e push.

## Conferência
- O alvo bate com a fase 2 (24,7% geral; 28,6% presencial; 19,9% remoto).
- Nenhuma variável posterior à admissão entrou no modelo.
- Calibração por faixa próxima do realizado no teste — score que
  promete 40% tem de realizar perto de 40%.
- A leitura separa o que o modelo prova (ordenar risco) do que só o
  grupo de controle provaria (efeito da intervenção).

## Sinergia
O score nasce das coortes (fase 2), usa o mart (fase 3) e alimenta a
fase 6: as faixas de risco por campus entram na discussão de metas e
bônus sem punir quem recebe a safra mais difícil. Na fase 7, é o
capítulo "do diagnóstico à ação".
