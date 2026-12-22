# Fase 4 — Scoring refeito: leitura executiva

A fase 4 reconstrói, com dados sintéticos e stack moderno, o scoring
de propensão à saída precoce: estimar já na admissão a probabilidade
de saída até 90 dias, para priorizar acompanhamento — nunca para
barrar contratação. A leitura cobre o modelo, a comparação com a
régua de complexidade, o diagnóstico para stakeholders, a estrutura de
direcionamento e a simulação de implantação. O detalhe de governança
está em `docs/fase-4-model-card.md`; as apresentações de operações e
técnica estão em `docs/fase-4-apresentacao-operacoes.pptx` e
`docs/fase-4-apresentacao-tecnica.pptx`.

## Desenho

- Alvo: saída até 90 dias, só admissões com janela completa
  (7.357 linhas, taxa geral de 24,7%; presencial 28,6%, remoto
  19,9% — confere com a fase 2).
- Só variáveis conhecidas na admissão: campus, operação, modo de
  trabalho, escolaridade e salário de entrada. Sem vazamento.
- Regressão logística explicável como modelo principal; gradient
  boosting apenas como régua de complexidade.
- Validação por corte temporal: treino nas admissões anteriores a
  2025 (5.301), teste nas de 2025 em diante (2.056).

## Resultado e comparação de modelos

- Regressão logística: AUC 0,582 no teste temporal; saída real de
  19,9% no decil de menor probabilidade prevista a 32,2% no de maior,
  com desvio médio ponderado de 2,0 pontos entre previsto e realizado
  e um decil fora de ordem — calibração suficiente para priorizar,
  não para prometer taxa por faixa.
- Gradient boosting: AUC 0,540, pior neste corte e mal calibrado — o
  decil mais alto prevê 47,6% e realiza 32,0%; o lift no decil alto é
  praticamente igual ao do modelo explicável (32,0% contra 32,2%).
- Decisão: fica o modelo explicável. Complexidade que não entrega
  desempenho é só custo de explicação, num instrumento que toca a
  entrada de pessoas na empresa.
- Sinal modesto e honesto: ordena risco e prioriza acompanhamento;
  não prevê o destino de ninguém e não veta ninguém.

## Auditoria da regra de uso

- Calibração por grupo boa: erro entre probabilidade média e saída
  real de no máximo 1 ponto percentual por campus e por modo.
- Mas um limiar global único concentra a sinalização: 43,3% das
  admissões de Natal e 40,0% das presenciais sinalizadas, contra 0,0%
  das remotas e 0,7% das híbridas. Calibração boa por grupo não basta;
  a regra de uso também precisa ser auditada.
- Regra adotada: sinalizar dentro de cada recorte campus × modo, para
  o acompanhamento alcançar todos os grupos e a comparação ser entre
  pares.

## Diagnóstico para stakeholders

O custo da saída precoce está concentrado, não espalhado. Para manter
100 pessoas após 90 dias, Natal presencial exige 46,4 reposições;
Belo Horizonte remoto, 19,0. O recorte presencial aparece no topo em
todos os campi. É onde o acompanhamento rende: apoiar quem entra onde
a entrada é mais frágil.

## Estrutura de direcionamento

- Faixas dentro de cada recorte campus × modo: alta (topo de 20% do
  risco relativo do recorte), média (20–50%) e baixa (restante).
- Grupo de controle de 20% das admissões, sem exibição do score, para
  medir o efeito do acompanhamento em vez de presumir. Desenho
  registrado; efeito não estimado nestes dados sintéticos e
  históricos.
- Ações por frente: recrutamento (alinhamento de expectativas na
  entrada), treinamento (buddy e check-ins programados nos primeiros
  dias) e gestão direta (acompanhamento reforçado da faixa alta).
- Métricas de acompanhamento: saída até 90 dias por faixa e recorte,
  reposições para manter 100 pessoas, efeito faixa alta contra
  controle, calibração por decil e auditoria de sinalização a cada
  safra nova.
- Score alto significa apoio mais próximo. Nunca veto, nunca critério
  de seleção, nunca decisão de desligamento.

## Simulação de implantação

A carga operacional foi simulada sobre a safra de 2025, para a decisão
não ser tomada no escuro:

- Lista operacional de 2.056 linhas, uma por admissão da safra.
- Faixa alta com 414 pessoas (20,1% da safra); saída retrospectiva de
  26,8% na faixa alta contra 21,9% na baixa; captura de 22,4% das
  saídas da safra.
- Carga de cerca de 71 check-ins por 100 admissões nesta simulação
  (72 no desenho), já descontado o grupo de controle.

## Limites

- Dados sintéticos com efeitos plantados: os números provam o método,
  não uma empresa real.
- AUC de 0,582 limita o uso a priorização agregada de acompanhamento;
  qualquer leitura individual é indevida.
- Limiar e faixas são quantis da própria safra avaliada (leitura
  retrospectiva) e a validação não aplica embargo de 90 dias entre
  treino e teste; em operação, o limiar viria da safra anterior
  fechada e seria aplicado na admissão.
- O modelo não reduziu turnover neste projeto; foi desenhado para que
  a redução, se vier, possa ser provada pelo grupo de controle.
