# Model card — Fase 4: score de turnover em 90 dias

## Identificação

- **Tipo:** classificação binária supervisionada (ML aplicado).
- **Alvo:** turnover em até 90 dias após a admissão (`dias_ate_saida <= 90`), só janela completa.
- **Resultado do modelo:** probabilidade estimada na admissão, convertida em faixa
  (alta/média/baixa) por limiar global da safra anterior para ordenar
  fila de acompanhamento. Score alto nunca é veto.
- **Stack:** Python, pandas, numpy, scikit-learn (`Pipeline`,
  `ColumnTransformer`, `OneHotEncoder`, `LogisticRegression`),
  matplotlib nos visuais. Versões fixadas em `requirements.txt`.
- **Estado:** laboratório com dados sintéticos. Não é sistema em
  produção, sem MLOps nem serving alegados.
- **Terminologia:** em português, *turnover*; em material em inglês,
  o termo usual é *attrition*.

## Dados e safras

8.000 admissões sintéticas (2023-01-01 a 2025-12-31); 7.357 com
janela completa de 90 dias; turnover até 90 dias de 24,7%. Censurados
ficam fora, nunca contados como retidos.

| Safra | Admissões | Papel |
|---|---|---|
| Treino | 2023 (n=2.624) | Ajustar o modelo |
| Limiar | abr–dez/2024 (n=2.012) | Distribuição de scores, sem rótulos |
| Operação/teste | jan–02/out/2025 (n=2.056) | Avaliar como uso real |

Modelo congelado em 2024-04-01 (rótulos de 2023 completam em
2024-03-30); limiar global congelado em 2024-12-31. Embargo de 90
dias por construção, verificável por datas e por teste automatizado.

## Features (só o que se sabe na admissão)

Campus (4), operação (4), modo de trabalho (3), escolaridade (3) e
faixa salarial de entrada (até R$ 1.900; R$ 1.901–2.500; acima de
R$ 2.500 — salário em faixas, não linear). One-hot com categoria de
referência: Belo Horizonte, Atendimento, Híbrido, Ensino médio, acima
de R$ 2.500. Pré-processamento dentro do `Pipeline`, ajustado só no
treino: nenhuma estatística do teste entra na transformação.

## Modelo e hiperparâmetros

Regressão logística explicável, `alpha=1.0`, `solver=lbfgs`,
`max_iter=1000`. Contraste: `HistGradientBoostingClassifier` com
parâmetros padrão do scikit-learn e semente 42, só para a régua de
complexidade — complexidade só entra se melhorar calibração e
captura fora da amostra. Não entrou: AUC 0,554 e ECE 0,066 contra
0,577 e 0,015 da logística.

Pesos principais (odds ratio): faixa até R$ 1.900, 1,52; Natal, 1,45;
presencial, 1,31; remoto, 0,80; superior incompleto, 0,71. Tabela
completa em `resultados/pesos_odds_ratio.csv`. Operação não tem
efeito plantado no gerador; seus OR estimados (1,07–1,18) são ruído
de estimação declarado, não achado.

## Regra de uso

Limiar global da safra de limiar: p50=0,234, p80=0,299. Faixa alta
(probabilidade ≥ p80): check-ins nos dias 7, 30 e 60. Média
(≥ p50): dia 30. Baixa: nenhum. No teste: alta 19,4%, média 30,4%,
baixa 50,1%; turnover da faixa alta de 32,3%; carga exibida de 70,9
check-ins por 100 admissões.

Controle de 20% estratificado por faixa × campus × modo, alocação
exata por maior resto, semente 42: 20,0% no total, 30 estratos
ocupados, desvio por estrato menor que uma pessoa. Score do controle
não é exibido; gestão usual mantida. Efeito do acompanhamento:
desenhado, não medido.

## Métricas fora da amostra temporal (teste 2025)

| Métrica | Logística | Oráculo (risco verdadeiro) | Boosting |
|---|---|---|---|
| AUC (IC95) | 0,577 (0,549–0,605) | 0,577 (0,550–0,605) | 0,554 (0,526–0,582) |
| Captura top 20% | 26,2% | 26,2% | 23,6% |
| Lift top 20% | 1,31 | 1,31 | 1,18 |
| ECE | 0,015 | 0,011 | 0,066 |

O oráculo usa os efeitos plantados documentados do gerador (base
22%; presencial +10 p.p.; Natal +6; salário < R$ 1.900 +8; superior
completo −4; 80% dos eventos até 90 dias). Serve só para medir o
teto do sinal em dados sintéticos; não é feature do modelo. O modelo
está no teto: discriminação modesta por construção dos dados.
Empates de score no corte do top 20% são desempatados pela data de
admissão (quem entrou antes, entra antes na fila), mesma regra das
filas abaixo; sem isso, a captura do oráculo, que tem poucos valores
distintos de risco, dependeria da ordem interna da ordenação.

## Decisão na mesma capacidade (~72 check-ins/100)

| Fila | Casos de turnover capturados/100 | Por check-in |
|---|---|---|
| Regra simples declarada | 11,33 | 0,157 |
| Score, limiar global | 11,24 | 0,158 |
| Oráculo, ranking global | 11,09 | 0,154 |
| Score, faixas por recorte | 10,26 | 0,143 |
| Aleatória esperada | 9,65 | 0,134 |

Score e regra simples empatam na prática nesta safra. Equalizar
cobertura por recorte custa 0,97 caso de turnover capturado por 100; por isso a
auditoria de cobertura é monitoramento, não equalização.

## Cobertura e limites de uso

Sinalização alta concentrada onde o risco absoluto é maior: Natal
43,8% (demais campi 6,2–7,7%); presencial 34,5%, híbrido 5,2%,
remoto 3,5%. Precisão da faixa alta: Natal 30,8%, Belo Horizonte
37,5%, Curitiba 39,3%, São Paulo 35,9%; presencial 34,4%, híbrido
21,9%, remoto 6,7% (n=15 na alta). Tabelas por campus, modo,
operação, escolaridade e faixa salarial em
`resultados/cobertura_*.csv`, supressão de célula n<30 marcada. Sem
atributos protegidos na base; sem promessa de equidade demográfica.
Uso proibido: veto de contratação ou permanência, estigma, decisão
sem registro humano.

## Retorno e poder

Retorno só como função do efeito em cenários: valor líquido = casos de turnover
evitados × custo de reposição (0,5×/1×/2× salário) − check-ins ×
custo por check-in (30 min a R$ 50/75/100 por hora). Cenário central:
custo de R$ 2.659/100, break-even de 1,20 casos de turnover evitados/100, redução
relativa exigida de 23,9% na faixa alta exibida. Efeito mínimo
detectável do controle na faixa alta: 16,4 p.p. (50,7% relativo),
acima do exigido — o desenho atual não detecta o efeito que pagaria
a operação. Nenhum retorno realizado alegado.

## Reprodução

```text
pip install -r requirements.txt
python pipeline_fase4.py --dados <admissoes.csv> --saida resultados
python -m unittest discover -s testes -v   # 8 testes
python gerar_visuais.py
```

Testes travam população, safras e embargo por datas, faixa salarial,
limiar global, teto do oráculo, preço da equalização, equilíbrio do
controle e números de manchete.
