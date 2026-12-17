# Fase 4 — Scoring refeito: leitura executiva

Reconstruí, com dados sintéticos e stack moderno, o scoring que operei
em 2010 e implantei com fornecedor em 2013–2015, corrigindo o que
na época eu não formalizava.

## Desenho

- Alvo: saída até 90 dias, só admissões com janela completa
  (7.357 linhas, taxa geral de 24,7%).
- Só variáveis conhecidas na admissão: campus, operação, modo de
  trabalho, escolaridade e salário de entrada. Sem vazamento.
- Regressão logística explicável como modelo principal.
- Validação por corte temporal: treino até 2024, teste em 2025.

## Resultado

- AUC 0,582 no teste temporal; calibração razoável por decil,
  saída real de 19,9% no decil mais baixo a 32,2% no mais alto.
- Sinal modesto e honesto, como o de 2010: prioriza
  acompanhamento, não veta ninguém.

## Auditoria de viés

- Calibração por grupo boa, mas limiar global concentra a
  sinalização em Natal (43,3%) e no presencial (40,0%), com 0,0%
  no remoto.
- Regra de uso: sinalizar dentro de cada recorte campus × modo,
  para o acompanhamento alcançar todos os grupos.
- Implantação desenhada com grupo de controle de 20% sem exibição
  do score, como em 2013–2015; efeito não estimado nos dados
  sintéticos.
