# Fase 3 — leitura executiva: experiência e comportamento no mesmo painel

Transformei o diagnóstico das fases 1 e 2 em um modelo analítico único:
duas tabelas fato — admissões e respondentes do listening — ligadas às
mesmas dimensões de campus, modo de trabalho e operação. É essa
conformação que permite colocar, campus a campus, o que as pessoas
diziam da experiência ao lado do que as coortes mostraram do
comportamento, sem juntar planilhas na mão.

## Decisões de desenho

- **Censura como regra do modelo, não do gráfico.** As flags de janela
  completa (30/60/90/180 dias) nascem no mart SQL e filtram todas as
  medidas de saída. Nenhuma safra recente parece reter mais só por não
  ter tido tempo de sair — o cuidado metodológico da fase 2 virou
  estrutura, não lembrança de quem monta o visual.
- **Normalização antes do modelo.** O modo de trabalho vinha grafado de
  um jeito no listening e de outro nas admissões, e a operação vinha
  "Back office" no listening e "Backoffice" nas admissões; o mart
  padroniza antes de conformar a dimensão, senão o cruzamento quebra
  em dois valores para o mesmo conceito.
- **Medidas versionadas.** As medidas DAX ficam em arquivo no
  repositório, legíveis e revisáveis, em vez de escondidas dentro de um
  binário. A definição de cada indicador — saída até 90 dias, retenção,
  percentual favorável, margem de erro — pode ser auditada linha a linha.
- **Dois desenhos oficiais de apresentação.** O modelo estrela é
  apresentado em Power BI, com as medidas DAX versionadas, e em painel
  Streamlit sobre os mesmos CSVs, reaplicando as regras do mart. Cada
  desenho prova uma coisa: o Power BI, modelagem dimensional e DAX na
  ferramenta de mercado; o Streamlit, reprodutibilidade por código sem
  licença, com Kaplan-Meier e intervalos de confiança no mesmo
  artefato. Prós, contras e critério de escolha por contexto estão em
  `docs/fase-3-desenho-apresentacao.md`. As definições de saída e
  retenção são as mesmas nos dois; o percentual favorável do painel
  agrega os cinco blocos, enquanto a medida DAX versionada é só do
  bloco bem-estar.

> **Estado da montagem.** O painel Streamlit está entregue e reproduz
> os valores de referência. As medidas DAX estão versionadas e
> corrigidas — inclusive o filtro que impede quem não saiu de contar
> como saída —, mas a montagem do arquivo `.pbix` e a conferência
> medida a medida dentro do Power BI ainda não foram executadas. Até
> essa conferência ser registrada, o desenho Power BI consta como
> oficial em montagem, não como prova executada; nenhum número desta
> leitura depende dele.

## Conferência

Um painel só vale se reproduz a análise que o originou. Recalculei os
números a partir das bases e eles batem com a leitura da fase 2:
base com janela completa de 90 dias de 7.357 admissões, saída até 90
dias de 24,7% no geral — 28,6% no presencial (base 3.737), 21,1% no
híbrido (base 2.173) e 19,9% no remoto (base 1.447); Natal com 28,2%
contra 22,8% de São Paulo; faixa salarial até R$ 1.900 com 30,2%
contra 22,9% acima dela; retenção geral de 75,3% em 90 dias. São
esses os valores de referência que a montagem em Power BI tem de
reproduzir, corte a corte, conforme a tabela do documento de desenho.

## O que o painel mostra

- **Visão geral:** os indicadores que resumem a empresa fictícia —
  admissões, retenção e saída em 90 dias, o gap entre presencial e
  remoto e o clima médio do listening.
- **Saída até 90 dias** por modo, campus e faixa salarial, com
  intervalos de confiança de 95% e evolução por safra mensal: a
  incerteza fica visível em vez de escondida atrás de um percentual
  seco.
- **Sobrevivência:** curvas de Kaplan-Meier por modo ou campus, com a
  retenção em 30/60/90/180/365 dias — onde exatamente a curva do
  presencial se descola das demais.
- **Listening:** mapa de calor campus × bloco de perguntas, com
  percentual favorável e margem de erro por campus.
- **Listening × coortes:** cada campus como um ponto — experiência de
  um lado, saída precoce do outro. Com apenas quatro campi, esse
  cruzamento é leitura de padrão, não prova estatística, e o painel
  declara essa ressalva na própria tela.

## O que isso sugere

A fase 1 ouviu onde a experiência era mais frágil; a fase 2 mediu onde
a saída precoce se concentrava. A fase 3 coloca as duas leituras no
mesmo modelo, com as mesmas dimensões e as mesmas regras — que é a
condição para, nas fases seguintes, pontuar risco, mapear território e
governar metas sem reconstruir a base a cada pergunta nova.
