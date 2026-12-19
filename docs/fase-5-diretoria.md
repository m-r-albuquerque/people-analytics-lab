# Fase 5 — Etapa de avaliação em diretoria e pool para visita presencial

## 1. Ponto de partida

A metodologia de seleção de nova localidade entregou um ranking de
20 candidatas construído por critérios declarados antes do cálculo:
filtro de escala mínima de 400 mil habitantes, quatro dimensões
(Labor Workforce, Structure, Incentives e Services), pesos de 1 a 8
com direção declarada, população em log com peso 3 e contagens
expressas como taxa por 100 mil habitantes. As três primeiras
posições foram Rio de Janeiro (63,8), Florianópolis (56,4) e Maceió
(54,4), com Brasília em quarto (53,9) e Porto Alegre em quinto
(53,5).

A etapa de diretoria é a instância em que o resultado quantitativo
encontra critérios qualitativos de decisão que, por natureza, não
pertencem ao modelo. Nesta etapa, três das maiores cidades do
conjunto — Rio de Janeiro, Brasília e Porto Alegre — foram
excluídas do estudo por decisão qualitativa, e o score foi
recalculado sobre as 17 candidatas restantes, com as quatro
cidades de presença atual incluídas apenas como referência
comparativa. O objetivo da etapa é definir, com justificativa
técnica, o pool de cidades a avaliar presencialmente: três ou
cinco finalistas.

## 2. Critérios qualitativos de exclusão de grandes capitais consolidadas

Exclusões dessa natureza se fundamentam em critérios de decisão que
o score não captura, formulados aqui como critérios gerais de
governança da expansão, e não como afirmações sobre localidades
específicas:

- **Custo total de ocupação e de operação.** Capitais de grande
  porte e mercado imobiliário consolidado tendem a concentrar os
  maiores custos de instalação, de aluguel e de folha indireta; uma
  diretoria pode decidir que a expansão deve buscar estrutura de
  custo mais leve que a das praças já consolidadas.
- **Concorrência e saturação do mercado de trabalho.** Onde a
  disputa por mão de obra qualificada já é intensa, o custo de
  atração e a rotatividade tendem a ser maiores; excluir praças
  saturadas protege a premissa de recrutamento contínuo a custo
  sustentável.
- **Poder de negociação de incentivos.** Localidades com demanda
  espontânea elevada por instalação tendem a oferecer incentivos
  menos negociáveis e contrapartidas mais rígidas; a expansão pode
  preferir praças em que a instalação representa ganho relevante
  para o poder público local e, portanto, margem real de
  negociação.
- **Complexidade e prazo de instalação.** Mercados consolidados
  costumam implicar licenciamento, adequação de imóveis e
  contratação em ambiente mais disputado, com prazos mais longos
  até a operação plena; o critério privilegia velocidade de
  implantação.
- **Diversificação geográfica e de risco.** Concentrar a expansão
  em outra grande capital reproduz o perfil de risco das praças
  atuais; diversificar para polos de porte intermediário distribui
  exposição a choques locais de custo, de regulação e de mercado
  de trabalho.
- **Sobreposição estratégica.** Praças muito próximas, em perfil e
  em área de influência, das localidades já ocupadas agregam menos
  cobertura nova ao footprint; o critério valoriza ganho marginal
  de presença territorial.
- **Governança da decisão.** Registrar a exclusão como critério
  qualitativo explícito, anterior ao recálculo, mantém a separação
  entre o que o modelo mede e o que a diretoria decide — condição
  para que o resultado continue auditável.

## 3. Recálculo do score sobre as 17 candidatas restantes

O recálculo aplica exatamente o mesmo método: mesmos pesos,
mesmas direções, população em log com peso 3 e contagens por 100
mil habitantes. A normalização min-max passa a ser feita entre as
17 candidatas restantes, porque o score é uma medida comparativa
dentro do conjunto elegível; retirar candidatas que ocupavam
extremos de algumas variáveis reescala as notas das demais, sem
alterar seus atributos. É por isso que as pontuações sobem e que
há uma inversão pontual de ordem em relação ao ranking original
(Goiânia passa Campo Grande): não é mudança de atributo, é mudança
da régua comparativa, efeito esperado e registrado do desenho.

| Posição | Cidade | Score | Posição no ranking de 20 |
|---:|---|---:|---:|
| 1 | Florianópolis/SC | 57,6 | 2 |
| 2 | Maceió/AL | 57,1 | 3 |
| 3 | Goiânia/GO | 54,6 | 7 |
| 4 | Campo Grande/MS | 54,1 | 6 |
| 5 | Teresina/PI | 52,7 | 8 |
| 6 | Salvador/BA | 52,0 | 9 |
| 7 | Belém/PA | 50,1 | 10 |
| 8 | São Luís/MA | 49,9 | 13 |
| 9 | Fortaleza/CE | 49,6 | 11 |
| 10 | Aracaju/SE | 49,6 | 12 |
| 11 | Recife/PE | 47,7 | 14 |
| 12 | Manaus/AM | 47,2 | 15 |
| 13 | Cuiabá/MT | 45,6 | 16 |
| 14 | Joinville/SC | 45,2 | 17 |
| 15 | Campinas/SP | 42,7 | 18 |
| 16 | Uberlândia/MG | 38,4 | 19 |
| 17 | João Pessoa/PB | 34,6 | 20 |

A leitura das margens orienta a definição do pool. Florianópolis e
Maceió formam um par destacado, separadas por 0,5 ponto entre si e
por 2,5 pontos do terceiro colocado. Da terceira à sexta posição,
as diferenças são pequenas: Goiânia e Campo Grande distam 0,5
ponto; Campo Grande e Teresina, 1,4; Teresina e Salvador, 0,7.
Trata-se de um bloco de candidatas praticamente equivalentes no
score, cuja ordem interna é sensível a qualquer variável isolada —
fato confirmado pela verificação de robustez da seção 5.

## 4. Comparativo com as cidades de presença atual

As quatro cidades onde a empresa já está presente — Natal, São
Paulo, Curitiba e Belo Horizonte — foram pontuadas na mesma escala
das 17 candidatas, sem participar da normalização e sem efeito
classificatório: funcionam como régua de referência do que a
operação já conhece. A população é real (IBGE, Estimativas da
População, referência em 1º de julho de 2025: São Paulo
11.904.961; Belo Horizonte 2.415.872; Curitiba 1.830.795; Natal
784.249 habitantes); as demais variáveis são sintéticas rotuladas,
geradas com semente fixa 42 pelas mesmas distribuições das
candidatas.

| Cidade atual | Score na escala das 17 | Leitura comparativa |
|---|---:|---|
| Belo Horizonte/MG | 51,9 | entre a 6ª e a 7ª posição |
| São Paulo/SP | 50,7 | entre a 6ª e a 7ª posição |
| Curitiba/PR | 50,4 | entre a 6ª e a 7ª posição |
| Natal/RN | 46,4 | entre a 12ª e a 13ª posição |

O comparativo cumpre três funções. Primeiro, calibra a ambição do
pool: as cinco primeiras candidatas pontuam acima da melhor cidade
atual na mesma régua, ou seja, o pool finalista representa ganho
de atratividade em relação ao footprint existente, e não apenas
reposição de praça. Segundo, expõe perfis: as cidades atuais têm
forças concentradas em dimensões distintas — força de trabalho em
Belo Horizonte e São Paulo, serviços em Curitiba —, o que ajuda a
ler, por contraste, o equilíbrio das finalistas. Terceiro, protege
a decisão de um erro comum: escolher uma nova localidade pior, nos
critérios declarados, que as praças que a operação já ocupa.

## 5. Robustez do pool

A verificação leave-one-out retira uma variável por vez e recalcula
o ranking das 17. Florianópolis e Maceió permanecem entre as cinco
primeiras nas 16 retiradas; Goiânia, em 14; Campo Grande, em 12;
Teresina e Salvador, em 8 cada. Já a terceira posição é instável:
Goiânia a ocupa em 9 das 16 retiradas, Campo Grande em 6. A
conclusão técnica é direta: o par de liderança é robusto, o bloco
da terceira à quinta posição é um conjunto equivalente, e qualquer
corte rígido em três finalistas descartaria candidatas
indistinguíveis das mantidas, com base em margens menores que a
incerteza do próprio exercício.

Os perfis por dimensão reforçam a complementaridade do bloco.
Florianópolis lidera em Structure (72,2); Maceió combina
Incentives (70,3) e Labor Workforce (54,1); Goiânia é forte em
Structure (71,5); Campo Grande lidera em Services (79,7);
Teresina lidera em Incentives (88,8). Cada finalista chega ao topo
por uma combinação distinta de forças — exatamente o tipo de
diferença que a visita presencial e a análise qualitativa foram
desenhadas para discriminar.

## 6. Decisão: avaliar presencialmente três ou cinco cidades

**Pool de três** (Florianópolis, Maceió e Goiânia): menor custo e
menor prazo de campo, decisão mais rápida. O custo técnico é
descartar, antes da verificação presencial, duas candidatas
(Campo Grande e Teresina) separadas da terceira posição por
margens de 0,5 e 1,9 ponto e com perfis de dimensão que nenhuma
das três mantidas reproduz.

**Pool de cinco** (acrescenta Campo Grande e Teresina): custo de
campo maior, em troca de decidir com evidência sobre todo o bloco
equivalente. O ganho técnico é triplo: a escolha final passa a
repousar em fatores verificados em campo, e não em décimos de
score; o poder de negociação com cada localidade aumenta quando há
alternativas reais e documentadas; e o risco de arrependimento —
descobrir, depois da instalação, que a quarta ou a quinta colocada
era superior nos fatores qualitativos — cai de forma desproporcional
ao custo de duas visitas adicionais.

A recomendação técnica é o pool de cinco. O custo de uma visita
presencial é pequeno diante do custo de instalar e operar uma nova
localidade por anos; a margem entre a terceira e a quinta posição
é menor que a incerteza das variáveis; e a etapa qualitativa só
cumpre sua função — discriminar o que o modelo não mede — se
receber candidatas que o modelo declarou equivalentes.

## 7. Ganhos técnicos da escolha fundamentada

- **Auditabilidade.** Cada etapa — filtro, pesos, princípios,
  exclusão qualitativa registrada, recálculo e pool — tem premissa
  declarada e pode ser refeita por terceiros com o mesmo resultado.
- **Separação entre modelo e decisão.** O score ordena; a diretoria
  exclui por critérios explícitos; o campo verifica. Nenhuma etapa
  finge fazer o trabalho da outra.
- **Proteção contra arbitrariedade.** Um pool definido por margens,
  robustez e perfis de dimensão substitui o carimbo sobre cidades
  escolhidas sem justificativa comparável.
- **Negociação.** Finalistas reais e documentadas melhoram as
  condições negociáveis de incentivo, imóvel e prazo em cada praça.
- **Aprendizado institucional.** O registro das premissas e das
  margens permite revisar a decisão no futuro e reaproveitar o
  método em expansões seguintes.

## 8. Limitações

Exceto a população, real e de fonte oficial, todas as variáveis são
sintéticas rotuladas, geradas com semente fixa 42 e sem
correspondência com fatos das cidades reais; o exercício demonstra
o método sobre a empresa fictícia e não afirma nada sobre as
localidades nomeadas. O score é comparativo dentro do conjunto:
excluir ou incluir candidatas reescala as notas. Os pesos são
julgamento de decisão declarado, não estimativas empíricas. A
saturação — confronto entre demanda de contratação e pool elegível
— permanece etapa própria, com premissas declaradas, e deve
acompanhar a análise qualitativa das finalistas antes da
recomendação final.
