# Fase 4 — leitura executiva

Projeto de machine learning aplicado a People Analytics: classificação
supervisionada de turnover em 90 dias (desligamento até 90 dias após a admissão), com validação temporal, calibração
e regra de uso governada. O modelo é deliberadamente simples e
explicável; o rigor está no desenho — limiar herdado da safra anterior,
embargo, controle estratificado e auditoria de cobertura. Score alto
nunca é veto: é fila de acompanhamento com capacidade declarada.

## A decisão

Priorizar acompanhamento nos primeiros 90 dias sob capacidade
limitada. Na admissão, só com o que se sabe nela (campus, operação,
modo de trabalho, escolaridade e faixa salarial), o score ordena a
fila: faixa alta com check-ins nos dias 7, 30 e 60; média no dia 30;
baixa sem check-in da fila. Carga exibida de 70,9 check-ins por 100
admissões, já descontado o controle de 20%.

## O desenho em uma linha do tempo

Três safras disjuntas: treino em 2023 (n=2.624), limiar com scores de
abr–dez/2024 (n=2.012, sem usar rótulos dessa safra) e operação/teste
de jan a 02/out/2025 (n=2.056 com janela completa de 90 dias). O
modelo só poderia existir em 2024-04-01, quando os rótulos de 2023
completam; o limiar global (p50=0,234; p80=0,299) congela em
2024-12-31 e é aplicado na admissão durante toda a operação. Embargo
de 90 dias por construção, verificável por datas. O teste nunca
escolhe o próprio limiar.

## O resultado, sem inflar

- **Modelo:** AUC 0,577 (IC95 0,549–0,605), captura de 26,2% dos
  casos de turnover no top 20%, lift 1,31, ECE 0,015. Discriminação modesta e
  declarada.
- **Teto do sinal:** pontuando o teste com o risco verdadeiro do
  gerador sintético documentado, o oráculo faz AUC 0,577 e captura
  26,2%. O modelo já está no teto do sinal plantado: não falta
  algoritmo, falta sinal. Gradient boosting, como contraste, faz
  AUC 0,554 e ECE 0,066 — pior e mal calibrado; a régua de
  complexidade mantém a logística explicável.
- **Decisão, mesma capacidade (~72 check-ins/100):** a fila do score
  com limiar global captura 11,24 casos de turnover por 100 admissões; a regra
  simples declarada (presencial e faixa até R$ 1.900 primeiro)
  captura 11,33; o oráculo em ranking global, 11,09; a fila aleatória
  esperada, 9,65. Leitura honesta: score e regra simples empatam na
  prática nesta safra (diferença de 0,10 por 100, cerca de duas
  pessoas); ambos ganham da aleatória. O valor do score aqui não é
  capturar mais que a regra — é ordenação fina, calibração,
  limiar rastreável e auditoria da regra de uso.
- **Preço das escolhas:** faixas p80/p50 dentro de cada recorte
  campus × modo, equalizando cobertura, capturam 10,26 por 100 —
  0,97 caso de turnover capturado por 100 a menos que o limiar global. Cobertura
  igualada não é risco igualado. A escolha final é limiar global, com
  a auditoria de cobertura como monitoramento e o preço declarado.
- **Cobertura monitorada:** com limiar global, a sinalização alta
  concentra-se onde o risco absoluto é maior — Natal 43,8% contra
  6,2–7,7% nos demais campi; presencial 34,5% contra 3,5% no remoto.
  Concentração declarada e acompanhada por campus, modo, operação,
  escolaridade e faixa salarial, com precisão da faixa alta ao lado
  (Natal 30,8%; presencial 34,4%; remoto 6,7% sobre n=15). Sem
  atributos protegidos na base, sem promessa de equidade demográfica.

## Sucesso e retorno

Sucesso não é AUC: é capturar mais casos de turnover que as alternativas com a
mesma capacidade, a um custo de operação cujo ponto de equilíbrio é
declarado em cenários, com controle estratificado para medir efeito
em uso real.

- **Financeiro, só cenários:** no cenário central (reposição de 1× o
  salário médio de entrada de R$ 2.223; check-in de 30 min a
  R$ 75/h), a operação custa R$ 2.659 por 100 admissões e o
  break-even é de 1,20 casos de turnover evitados por 100 — redução relativa de
  23,9% nos casos de turnover da faixa alta exibida. Na grade completa de
  cenários, 0,40 a 3,19 casos de turnover evitados por 100. Nenhum retorno realizado é
  alegado: efeito do acompanhamento é desenhado, não medido.
- **Poder do controle:** faixa alta exibida n=319, controle n=80,
  turnover de 32,3%. O efeito mínimo detectável (alfa 5%, poder 80%) é
  de 16,4 p.p. (50,7% relativo) — maior que a redução exigida pelo
  break-even central. O desenho atual não detecta o efeito que
  pagaria a operação; em uso real, ampliar safra ou tempo de leitura
  antes de prometer retorno.
- **Critério de parar, pré-registrado:** fila sem ganho sobre as
  alternativas na mesma capacidade, calibração degradada, carga acima
  da capacidade ou efeito abaixo do break-even com IC excluindo o
  necessário implicam revisão ou encerramento. Score não vira ritual.

## Limites

Dados sintéticos de empresa fictícia; efeito do acompanhamento
desenhado, não medido; retorno só em cenários e break-even; auditoria
de cobertura operacional, sem atributos protegidos; modelo simples
por escolha, ML aplicado em consolidação sobre base estatística
sênior, sem produção nem MLOps alegados. Reprodução: pipeline único
testado, versões fixadas, números de manchete travados por testes.
