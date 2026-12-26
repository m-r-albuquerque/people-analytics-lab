# Fase 3 — desenho da camada de apresentação: dois desenhos oficiais

A fase 3 coloca o listening (fase 1) e as coortes (fase 2) da mesma
empresa fictícia no mesmo modelo analítico. A decisão registrada neste
documento é sobre a última camada desse modelo, a de apresentação:
**os dois desenhos são oficiais** — Power BI sobre o mart estrela e
painel Streamlit sobre os CSVs — porque cada um prova uma coisa
diferente, e nenhum dos dois, sozinho, prova as duas.

## O que é comum aos dois desenhos

A definição analítica não muda com a ferramenta. Os dois desenhos
partem das mesmas premissas, nesta ordem:

1. **Duas tabelas fato, dimensões conformadas.** `fato_admissoes`
   (8.000 admissões) e `fato_respondentes` (6.000 respondentes)
   compartilham `dim_campus`, `dim_modo_trabalho` e `dim_operacao`.
   É a conformação que permite colocar experiência e comportamento
   lado a lado pelos mesmos cortes, sem juntar planilhas na mão.
2. **Normalização antes da conformação.** O modo de trabalho vinha
   minúsculo no listening ("presencial") e capitalizado nas admissões
   ("Presencial"); a operação vinha grafada "Back office" no
   listening e "Backoffice" nas admissões. Sem padronizar antes de
   unir, a dimensão conformada quebra em dois valores para o mesmo
   conceito — `dim_operacao` nasceria com cinco valores para quatro
   operações. A grafia padronizada é **Backoffice** e o modo
   capitalizado, como declara o dicionário de dados.
3. **Censura como regra do modelo, não do gráfico.** As flags de
   janela completa (30/60/90/180 dias) nascem no mart e filtram todas
   as medidas de saída. Nenhuma safra recente parece reter mais só
   por não ter tido tempo de sair. No horizonte de 90 dias, a base
   com janela completa é de 7.357 das 8.000 admissões.
4. **Saída conta só quem saiu.** O numerador da saída até 90 dias
   reúne admissões com `dias_ate_saida` preenchido e até 90; quem não
   saiu não entra. Em DAX isso exige o filtro explícito
   `dias_ate_saida <> BLANK ()`, porque em comparação numérica o
   branco é tratado como zero e entraria como saída imediata — sem o
   filtro, a medida contaria 95,3% de saída em vez de 24,7%.

Sobre essas premissas, a camada de apresentação pode ser trocada sem
mudar nenhuma definição de saída e retenção. Uma diferença declarada
permanece: o percentual favorável do painel Streamlit agrega os cinco
blocos do listening, enquanto a medida DAX versionada é só do bloco
bem-estar. São indicadores distintos com nomes distintos, não o mesmo
número em duas ferramentas.

## Desenho 1 — Power BI sobre o mart estrela

Modelo estrela clássico de BI: dimensões conformadas ligadas às duas
fatos com relacionamentos 1:N de direção única, medidas em DAX
versionadas em `powerbi/medidas.dax` e o arquivo `.pbix` como binário
de referência da montagem.

**Prós**

- É a ferramenta de mercado para BI corporativo: prova domínio do
  fluxo que uma área de dados espera encontrar — importar o mart,
  modelar em estrela, escrever DAX com contexto de filtro e montar
  páginas executivas.
- O modelo estrela com dimensões conformadas fica visível e
  navegável: relacionamentos, cardinalidade e direção de filtro são
  inspecionáveis por quem abre o arquivo.
- As medidas DAX com `CALCULATE` e as flags de janela mostram a
  censura resolvida dentro da medida, não no visual: qualquer corte
  novo herda a regra.
- Página executiva pronta para leitura sem ambiente de código:
  quem recebe abre e filtra.

**Contras**

- O `.pbix` é binário: não se revisa em diff, não se lê em texto e
  pode divergir das medidas versionadas sem deixar rastro. Por isso
  as medidas vivem em arquivo no repositório e o binário é só
  referência da montagem.
- Depende de instalação local pesada e, para publicar e compartilhar
  com governança, de licença e serviço; a reprodução por terceiros
  exige a mesma ferramenta.
- Medida escrita e não executada é promessa, não prova: foi assim
  que o erro do branco como zero sobreviveu até a auditoria. O
  desenho só se fecha com a montagem executada e conferida contra os
  valores de referência abaixo.

**O que prova e o que não prova.** Prova modelagem dimensional e DAX
aplicados ao problema. Não prova reprodutibilidade por código nem
automação: sem o arquivo de medidas versionado ao lado, o binário
sozinho não conta como o número foi definido.

## Desenho 2 — painel Streamlit sobre os CSVs

Painel em Python (`python/painel_coortes.py`) lendo os CSVs das fases
1 e 2 e reaplicando as regras do mart: janela completa por horizonte,
Kaplan-Meier com censura, favorável e margem de erro.

**Prós**

- Tudo é código versionado: definição, cálculo e apresentação se
  revisam linha a linha, e qualquer pessoa com o repositório
  reproduz o painel a partir dos CSVs, sem licença.
- Reproduz a análise que o originou — é a conferência executável de
  que os números das fases 1 e 2 sobrevivem à camada de
  apresentação.
- Permite o que a ferramenta de BI não entrega de prateleira neste
  desenho: curvas de Kaplan-Meier por modo e campus e intervalos de
  confiança desenhados junto do percentual.
- Leve de rodar e de compartilhar como código; o tema e os textos de
  ressalva vivem no mesmo arquivo que calcula.

**Contras**

- Não prova a ferramenta de mercado: quem avalia competência em BI
  corporativo procura modelo estrela e DAX, e o painel não os exibe.
- Lê os CSVs e reaplica as regras em Python, em vez de consumir o
  mart: a regra de censura existe em dois lugares (SQL/DAX e Python)
  e pode divergir se um dos lados mudar sem o outro.
- Exige ambiente Python para abrir; não é o artefato que uma área de
  negócio consome sem apoio técnico.
- O favorável exibido agrega os cinco blocos e não aplica a
  ponderação de raking nem a supressão de células da fase 1 nesta
  camada — declarado no método do painel, para não ser lido como o
  indicador ponderado da fase 1.

**O que prova e o que não prova.** Prova reprodutibilidade,
transparência de método e leitura executiva construída por código.
Não prova domínio de Power BI nem de modelagem dimensional em
ferramenta de BI.

## Critério de escolha por contexto

| Contexto | Desenho indicado | Por quê |
|---|---|---|
| Leitura de gestão em ferramenta de BI corporativa | Power BI | Modelo estrela e DAX inspecionáveis na ferramenta de mercado |
| Auditoria de método e reprodução por terceiros | Streamlit | Código e dados abertos, sem licença |
| Leitura executiva recorrente em área de negócio | Power BI | Filtro e página prontos, sem ambiente de código |
| Análise com sobrevivência e incerteza desenhada | Streamlit | Kaplan-Meier e IC no mesmo artefato |
| Conferência de que a apresentação reproduz a análise | Os dois, um contra o outro | Divergência entre camadas é sinal de erro de definição |

Manter os dois não é duplicação por indecisão: é a mesma definição
analítica provada em duas camadas com forças complementares, e a
conferência cruzada entre elas é parte do controle de qualidade.

## Conferência entre as duas camadas

Painel que não reproduz a análise é decoração. Os valores de
referência abaixo foram recomputados a partir de `dados/admissoes.csv`
e `dados/respondentes.csv` e conferem com as leituras das fases 1 e 2;
são eles que cada camada tem de reproduzir, corte a corte, antes de
qualquer leitura nova.

| Indicador | Valor de referência |
|---|---|
| Admissões | 8.000 |
| Base com janela completa de 90 dias | 7.357 |
| Saídas até 90 dias (n) | 1.817 |
| Saída até 90 dias, geral | 24,7% |
| Retenção em 90 dias, geral | 75,3% |
| Presencial — base / saída até 90 dias | 3.737 / 28,6% |
| Híbrido — base / saída até 90 dias | 2.173 / 21,1% |
| Remoto — base / saída até 90 dias | 1.447 / 19,9% |
| Natal — saída até 90 dias | 28,2% |
| São Paulo — saída até 90 dias | 22,8% |
| Respondentes | 6.000 |
| Favorável bem-estar — Belo Horizonte | 65,2% (margem de erro 3,2 p.p.) |
| Favorável bem-estar — Natal | 58,0% (margem de erro 2,1 p.p.) |

Regras da conferência:

- Percentual se confere na casa decimal publicada; base e numerador
  se conferem inteiros, sem tolerância.
- Divergência não se corrige ajustando o número para caber: registra-se
  a divergência, procura-se a definição que divergiu — janela,
  branco como zero, dimensão não normalizada — e corrige-se a
  definição.
- O favorável de bem-estar (DAX) e o favorável agregado dos cinco
  blocos (Streamlit) não são comparáveis entre si; cada um se confere
  contra a sua própria definição.

**Estado da conferência.** Os dois desenhos estão executados e
conferidos contra os valores de referência: o painel Streamlit
reproduz a análise por código e o painel Power BI estendido, de cinco
páginas, está montado sobre o mart estrela com medidas DAX
versionadas e capturas publicadas em `powerbi/`. O Power BI consta
como prova executada; o Streamlit segue como conferência
reproduzível por código.
