# Fase 4 — model card: scoring de saída até 90 dias

## Para que serve
Estimar, já na admissão, a probabilidade de saída até 90 dias, para
priorizar acompanhamento reforçado nos primeiros meses. Não serve
para barrar contratação, ordenar candidatos nem decidir desligamento:
score alto vira cuidado, nunca veto.

## Dados e alvo
- Mesma empresa fictícia das fases 1–3, dados sintéticos.
- Base de modelagem: 7.357 admissões com janela completa de 90 dias
  (censura tratada como na fase 2). Saída até 90 dias: 24,7% no
  geral, 28,6% no presencial, 19,9% no remoto — confere com a fase 2.
- Só variáveis conhecidas na admissão: campus, operação, modo de
  trabalho, escolaridade e salário de entrada. Nada posterior ao
  dia 1 entra, para não vazar o futuro para dentro do modelo.

## Modelo e validação
- Regressão logística, escolhida por ser explicável para a operação.
- Validação por corte temporal: treino nas admissões anteriores a
  2025 (5.301), teste nas de 2025 em diante (2.056). Sem sorteio —
  é assim que o modelo seria usado de verdade.
- AUC no teste: 0,582. Sinal modesto e honesto, na mesma ordem de
  grandeza do scoring que operei em 2010: ordena risco, não prevê
  o destino de ninguém.
- Calibração por decil no teste: a saída real sobe de 19,9% no decil
  de menor probabilidade prevista para 32,2% no de maior, com desvio
  médio ponderado de 2,0 pontos entre previsto e realizado e um decil
  fora de ordem (o terceiro, 14,1%) — calibração suficiente para
  priorizar, não para prometer taxa por faixa.
- O limiar de sinalização e as faixas por recorte são quantis da
  própria safra avaliada (leitura retrospectiva). Em operação, o
  limiar viria da safra anterior fechada e seria aplicado na
  admissão; a validação aqui também não aplica embargo de 90 dias
  entre treino e teste.

## Auditoria por recorte (teste)
Sinalizado = estar nos 20% de maior probabilidade prevista
(limiar de 0,296 no teste).

- A calibração por grupo é boa: o erro entre probabilidade média e
  saída real fica em no máximo 1 ponto percentual por campus e por
  modo de trabalho. O modelo não promete errado para nenhum grupo.
- Mas a sinalização se concentra: 43,3% das admissões de Natal e
  40,0% das presenciais são sinalizadas, contra 0,0% das remotas e
  0,7% das híbridas. Com um limiar global único, o acompanhamento
  reforçado praticamente só chegaria ao presencial de Natal — e
  nenhuma saída remota seria alcançada por ele.
- Leitura: a concentração reflete onde a saída real é maior (Natal
  27,4% e presencial 28,2% no teste), mas, como regra de uso, o
  limiar global é injusto na cobertura. A implantação deve sinalizar
  dentro de cada recorte (por exemplo, os 20% de maior risco de cada
  campus × modo), para o acompanhamento existir em todos os grupos
  e a comparação ser entre pares.

## Implantação desenhada (não estimada)
- Grupo de controle de 20% sem exibição do score, para medir o
  efeito do acompanhamento — desenho registrado, efeito não estimado
  nestes dados sintéticos e históricos. É a mesma ressalva honesta
  que acompanha o claim do OnTarget — o scoring operacional de propensão ao turnover implantado com fornecedor global em 2013–2015 —: o modelo prova ordenar risco;
  só o controle provaria o efeito da intervenção.
- Regra de uso: sinalização dentro do recorte, acompanhamento
  reforçado, proibido uso como veto ou critério de seleção.
- Revalidação a cada safra nova: AUC, calibração por decil e a
  auditoria por recorte rodam de novo antes de qualquer decisão.

## Limitações
- Dados sintéticos com efeitos plantados: os números provam o
  método, não uma empresa real.
- AUC de 0,582 limita o uso a priorização agregada de
  acompanhamento; qualquer leitura individual é indevida.
- Variáveis de admissão não capturam gestão, treinamento nem
  experiência dos primeiros dias — justamente onde a intervenção
  atua. O score diz onde olhar, não por que a pessoa sai.
