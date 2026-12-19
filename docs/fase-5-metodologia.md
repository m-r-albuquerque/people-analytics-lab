# Fase 5 — Metodologia de seleção de nova localidade

> Etapa quantitativa. A decisão final — exclusões de diretoria e pool de cinco visitas — está em `docs/fase-5-diretoria.md` e `docs/fase-5-leitura.md`.


## 1. Pergunta de decisão

A pergunta que orienta esta fase é onde expandir a operação para
uma localidade em que a empresa fictícia ainda não está presente.
A resposta esperada não é uma cidade vencedora automática, e sim
uma lista curta e defensável de finalistas, construída por critérios
declarados antes do cálculo e complementada, na etapa final, por
fatores qualitativos que não pertencem ao modelo quantitativo.

O desenho decorre de três princípios declarados de partida:

1. **Escala mínima é filtro, não critério de qualidade.** Uma
   localidade precisa de massa populacional suficiente para sustentar
   recrutamento contínuo; acima desse piso, tamanho é capacidade,
   não mérito.
2. **Escala entra uma única vez.** O fator quantidade de população
   aparece em uma só variável do score, para não ser contado
   repetidas vezes por variáveis correlacionadas com o tamanho da
   cidade.
3. **Atributos são comparados como densidade.** Variáveis de
   contagem são expressas em proporção à população, de modo que o
   ranking compare a intensidade de cada atributo por habitante, e
   não o porte absoluto da cidade.

Todas as escolhas a seguir — filtro, dimensões, pesos, forma
funcional e verificações — são aplicações desses princípios.

## 2. Universo e filtro de escala mínima

O universo é o conjunto de municípios brasileiros. Sobre ele incide
um único filtro de escala: ao menos 400 mil habitantes. O piso
garante pool potencial compatível com uma operação de atendimento
em crescimento e com reposição contínua de quadro, sem transformar
o tamanho em objeto da comparação: quem passa do filtro já atende
ao requisito de escala, e a diferenciação entre candidatas passa a
ser feita pelos atributos das seções seguintes.

A população de cada candidata é dado real, das Estimativas da
População do IBGE com referência em 1º de julho de 2025, com fonte
e ano registrados na própria base. É a única variável real do
exercício; as demais são sintéticas rotuladas, conforme a seção 10.

## 3. Exclusão dos campi atuais e seleção das candidatas

A pergunta é de expansão, portanto os campi atuais — Natal, São
Paulo, Curitiba e Belo Horizonte — e suas regiões metropolitanas
ficam fora do conjunto. Das cidades acima do filtro e fora das
áreas já ocupadas, selecionam-se 20 candidatas com estratificação
por região, entre capitais e polos interioranos, de forma a cobrir
o território sem concentrar a comparação em uma única macrorregião.

As 20 candidatas, com população IBGE 2025, são: Manaus/AM
(2.303.732), Belém/PA (1.397.315), Fortaleza/CE (2.578.483),
Salvador/BA (2.564.204), Recife/PE (1.588.376), São Luís/MA
(1.089.215), Maceió/AL (994.952), Teresina/PI (905.692), João
Pessoa/PB (897.633), Aracaju/SE (630.932), Brasília/DF (2.996.899),
Goiânia/GO (1.503.256), Campo Grande/MS (962.883), Cuiabá/MT
(691.875), Rio de Janeiro/RJ (6.730.729), Campinas/SP (1.187.974),
Uberlândia/MG (761.835), Porto Alegre/RS (1.388.794), Joinville/SC
(664.541) e Florianópolis/SC (587.486). A menor candidata supera o
piso com margem, e nenhuma coincide com campus atual.

## 4. Dimensões e variáveis

A estrutura de variáveis segue a metodologia de referência de nova
localidade, organizada em quatro dimensões: **Labor Workforce**,
**Structure**, **Incentives** e **Services**. Cada variável tem peso
declarado na escala de 1 a 8 e direção declarada, maior/melhor ou
menor/melhor, definidos antes do cálculo a partir do papel de cada
atributo na decisão:

**Labor Workforce** — qualidade e disponibilidade da força de
trabalho:

| Variável | Peso | Direção |
|---|---:|---|
| População (real, IBGE 2025) | 3 | maior/melhor |
| Faixa de 18 a 35 anos (%) | 7 | maior/melhor |
| Escolaridade média (anos) | 6 | maior/melhor |
| Universidades (taxa por 100 mil hab.) | 5 | maior/melhor |
| Nível de inglês (%) | 4 | maior/melhor |
| Concorrência de empresas (taxa por 100 mil hab.) | 6 | menor/melhor |

**Structure** — condições físicas e de entorno da instalação:

| Variável | Peso | Direção |
|---|---:|---|
| Imóveis disponíveis (taxa por 100 mil hab.) | 6 | maior/melhor |
| Preço do m² | 7 | menor/melhor |
| Criminalidade (taxa por 100 mil hab.) | 5 | menor/melhor |
| Grandes empresas (taxa por 100 mil hab.) | 3 | maior/melhor |

**Incentives** — ambiente institucional e trabalhista:

| Variável | Peso | Direção |
|---|---:|---|
| Incentivos fiscais (índice) | 7 | maior/melhor |
| Estabilidade institucional (índice) | 5 | maior/melhor |
| Processos trabalhistas (taxa) | 4 | menor/melhor |
| Força sindical (índice) | 3 | menor/melhor |

**Services** — conectividade da localidade:

| Variável | Peso | Direção |
|---|---:|---|
| Voos semanais (taxa por 100 mil hab.) | 4 | maior/melhor |
| Horas de voo desde São Paulo | 4 | menor/melhor |

A leitura dos pesos é a da decisão: conduzem o ranking a faixa
etária de recrutamento, o custo do m² e os incentivos (peso 7),
seguidos de escolaridade, concorrência e disponibilidade de imóveis
(peso 6). Critérios de apoio, como população, grandes empresas e
força sindical, recebem peso 3. O peso total é 79.

Dois registros de desenho completam a estrutura. Primeiro, a
variável de mandato ou partido do prefeito, presente em estudos
anteriores, não integra o modelo: é politicamente sensível e
instável no horizonte da decisão, e o que ela pretendia capturar é
representado por estabilidade institucional e por regras de
incentivo verificáveis. Segundo, os fatores aceleradores ligados a
agentes já contratados na cidade — quantidade, absenteísmo e
attrition — entram como desenho documentado, não como dado, pois
não há contratados nas candidatas da empresa fictícia; universidades
locais, o quarto fator acelerador, é variável do score.

## 5. Princípio da escala única: população em log, peso 3

Pelo primeiro princípio, o filtro de 400 mil habitantes já garante
escala mínima. Acima do piso, população adicional é capacidade de
absorção, não qualidade da localidade, e a capacidade volta a ser
tratada onde ela de fato importa: na etapa de saturação, que
confronta demanda e pool elegível em termos absolutos. Por isso a
variável população entra no score como critério de apoio, com peso
3 — 3 de 79 pontos de peso total (3,8%) —, no mesmo nível de
grandes empresas e força sindical, sem competir com as variáveis
que descrevem força de trabalho, custo e atratividade.

A forma funcional é logarítmica porque a vantagem de escala é
proporcional, não linear: dobrar a população de uma candidata não
dobra sua atratividade. Em log, as diferenças entre candidatas
grandes são comprimidas na medida certa e a variável ordena sem
dominar: o efeito máximo do critério no score final é de 3,8
pontos entre a maior e a menor candidata.

## 6. Princípio da densidade: contagens como taxa por habitante

Pelo segundo e terceiro princípios, nenhuma variável de contagem
entra no score em valor absoluto. Universidades, concorrência de
empresas, imóveis disponíveis, grandes empresas e voos semanais são
convertidas em taxa por 100 mil habitantes antes da normalização.

A razão é de construção, não de preferência por resultado: uma
contagem absoluta cresce com o tamanho da cidade, de modo que
incluí-la como está contaria a população outra vez, agora disfarçada
de atributo. A taxa por habitante mede a densidade do atributo —
quantas universidades, quanta concorrência, quanta oferta de imóveis
existem para cada 100 mil habitantes — e é essa densidade que
interessa à operação: formação de mão de obra, disputa por
candidatos, facilidade de instalação e conectividade relativas ao
porte do mercado local. Com a conversão, o fator quantidade de
população fica restrito à variável população, na forma e no peso da
seção anterior.

Variáveis já expressas como percentual, taxa, índice ou média —
faixa de 18 a 35 anos, escolaridade, nível de inglês, preço do m²,
criminalidade por 100 mil, incentivos, estabilidade, processos
trabalhistas, força sindical e horas de voo — já são medidas de
intensidade e entram sem conversão.

## 7. Cálculo do score

Cada variável é normalizada por min-max para a escala de 0 a 100
entre as 20 candidatas, respeitada a direção declarada: nas
variáveis menor/melhor, o menor valor recebe 100. O score da cidade
é a média ponderada das variáveis normalizadas, com os pesos da
seção 4. O resultado é um ranking de atratividade relativa dentro
do conjunto de candidatas — leitura comparativa entre as 20, não
nota absoluta de qualidade urbana.

## 8. Saturação

O score ordena atratividade; a saturação verifica capacidade. Para
cada candidata, confronta-se a demanda de contratação prevista com
o pool elegível estimado a partir da população e da faixa etária de
recrutamento, com premissas declaradas de elegibilidade, conversão
de recrutamento e reposição por turnover. É nesta etapa, e não no
score, que o tamanho absoluto da cidade cumpre seu papel: uma
localidade atrativa mas com pool estreito satura cedo e limita o
crescimento; uma localidade de pool amplo sustenta expansão e
reposição por mais tempo. As premissas são registradas junto do
cálculo, para que a leitura de capacidade possa ser refeita sob
outras hipóteses de demanda sem alterar o ranking de atratividade.

## 9. Sensibilidade como verificação de robustez

Declarados princípios, variáveis e pesos, resta verificar se a
conclusão depende de um único critério. A sensibilidade
leave-one-out retira uma variável por vez e recalcula o ranking:
se as finalistas se mantêm, a lista curta é propriedade do conjunto
de critérios; se uma retirada muda o grupo, essa dependência é
registrada como parte do resultado, e não escondida. A verificação
inclui a leitura de dominância do tamanho — correlação entre
posição no ranking e população — como conferência de que os
princípios de escala única e densidade foram de fato cumpridos pelo
desenho. Sensibilidade, aqui, é instrumento de robustez do desenho
declarado, não busca de configuração alternativa.

## 10. Seleção das finalistas e resultado

Aplicados filtro, dimensões, pesos e princípios, o ranking das 20
candidatas é:

| Posição | Cidade | Score |
|---:|---|---:|
| 1 | Rio de Janeiro/RJ | 63,8 |
| 2 | Florianópolis/SC | 56,4 |
| 3 | Maceió/AL | 54,4 |
| 4 | Brasília/DF | 53,9 |
| 5 | Porto Alegre/RS | 53,5 |
| 6 | Campo Grande/MS | 52,2 |
| 7 | Goiânia/GO | 51,5 |
| 8 | Teresina/PI | 50,1 |
| 9 | Salvador/BA | 49,0 |
| 10 | Belém/PA | 47,9 |
| 11 | Fortaleza/CE | 47,5 |
| 12 | Aracaju/SE | 47,5 |
| 13 | São Luís/MA | 47,3 |
| 14 | Recife/PE | 46,1 |
| 15 | Manaus/AM | 45,3 |
| 16 | Cuiabá/MT | 44,8 |
| 17 | Joinville/SC | 43,9 |
| 18 | Campinas/SP | 41,0 |
| 19 | Uberlândia/MG | 37,0 |
| 20 | João Pessoa/PB | 33,9 |

As três finalistas são Rio de Janeiro, Florianópolis e Maceió. A
leitura do resultado inclui as margens: Brasília, em quarto, está a
0,5 ponto da terceira posição, e Porto Alegre, em quinto, a 0,9
ponto — distâncias pequenas diante da natureza sintética das
variáveis, que recomendam tratar o grupo de finalistas como lista
curta para aprofundamento, e não como veredito. A correlação de
Spearman entre posição e população é de −0,31: cidades maiores
tendem a posições melhores apenas de forma moderada, coerente com
um desenho em que escala conta uma única vez e os demais critérios
medem densidade.

## 11. Etapa qualitativa fora do modelo e visita presencial

O modelo quantitativo entrega finalistas; a decisão entre elas
depende de fatores que não entram no score por natureza, não por
omissão: política local e disposição do poder público, incentivos
efetivamente negociáveis e suas contrapartidas, disponibilidade
real de imóveis adequados à operação, e condições de instalação e
de deslocamento dos futuros colaboradores. Esses fatores são
levantados em análise qualitativa profunda das três finalistas,
incluindo visita presencial a cada uma, com roteiro de verificação
em campo:

- agenda institucional: secretaria de desenvolvimento, regras e
  prazos de incentivo, contrapartidas exigidas e histórico de
  empresas instaladas;
- imóveis: visita a opções reais, área, pé-direito, energia,
  conectividade, prazo de adequação e custo total de ocupação;
- força de trabalho no território: instituições de ensino,
  concorrentes instalados, rotas e tempos de transporte público
  nos horários de turno;
- entorno e serviços: segurança percebida, alimentação, saúde e
  acesso ao aeroporto;
- registro padronizado por finalista, com evidências e pendências,
  para comparação lado a lado com o resultado quantitativo e com a
  leitura de saturação.

A recomendação final combina as três leituras — score, saturação e
campo — com as divergências explicitadas, em vez de fundi-las em um
número único.

## 12. Limitações

- **Dados sintéticos rotulados.** Exceto a população, real e de
  fonte oficial, todas as variáveis são sintéticas, geradas com
  semente fixa 42 e sem correspondência com fatos das cidades
  reais. O ranking demonstra o método sobre a empresa fictícia; não
  afirma nada sobre as localidades nomeadas.
- **Geração das contagens.** As contagens sintéticas foram geradas
  com crescimento logarítmico em relação à população, mais lento que
  o proporcional. Ao serem expressas como taxa por habitante,
  resultam negativamente correlacionadas com o tamanho da cidade, o
  que favorece candidatas menores neste exercício. Em dados reais, a
  taxa por habitante é a medida de densidade correspondente ao
  desenho; a magnitude da posição das menores candidatas aqui deve
  ser lida com essa ressalva.
- **Normalização relativa.** Min-max entre as 20 candidatas torna o
  score comparativo dentro do conjunto: incluir ou retirar uma
  candidata altera as notas, ainda que não altere os atributos das
  demais. A leitura correta é de ordenação para lista curta, não de
  índice absoluto.
- **Pesos declarados, não estimados.** Os pesos expressam julgamento
  de decisão registrado antes do cálculo; a sensibilidade
  leave-one-out delimita quanto a conclusão depende deles, mas não
  os valida empiricamente.
- **Fatores aceleradores incompletos.** Sem contratados nas
  candidatas, quantidade, absenteísmo e attrition de agentes locais
  permanecem desenho documentado; em aplicação real, esses desfechos
  observados exigiriam ajuste de mix antes de entrar no score.
- **Saturação dependente de premissas.** A leitura de capacidade
  vale sob as premissas declaradas de demanda, elegibilidade e
  conversão; premissas distintas deslocam o ponto de saturação sem
  alterar o ranking de atratividade.
