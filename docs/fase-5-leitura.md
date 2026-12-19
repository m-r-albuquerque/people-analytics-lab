# Fase 5 — Nova localidade: leitura executiva

## Pergunta de decisão

Onde expandir a operação para uma localidade em que a empresa
fictícia ainda não está presente? A entrega da fase não é uma cidade
vencedora automática, e sim um pool curto e defensável de finalistas
para verificação presencial, construído por critérios declarados
antes do cálculo e complementado, na etapa final, por fatores
qualitativos que não pertencem ao modelo quantitativo.

## Método

O desenho parte de três princípios declarados. Primeiro, escala
mínima é filtro, não critério de qualidade: acima do piso de 400 mil
habitantes, tamanho é capacidade, não mérito. Segundo, escala entra
uma única vez: o fator quantidade de população aparece em uma só
variável do score. Terceiro, atributos são comparados como
densidade: variáveis de contagem são expressas como taxa por 100 mil
habitantes, para o ranking medir a intensidade de cada atributo por
habitante, e não o porte absoluto da cidade.

Desses princípios decorrem as escolhas do estudo. O universo de
municípios brasileiros é filtrado pelo piso de 400 mil habitantes;
os campi atuais — Natal, São Paulo, Curitiba e Belo Horizonte — e
suas regiões metropolitanas ficam fora, porque a pergunta é de
expansão; e 20 candidatas são selecionadas com estratificação por
região, entre capitais e polos interioranos. A população é dado
real, das Estimativas da População do IBGE com referência em 1º de
julho de 2025; as demais variáveis são sintéticas rotuladas.

As variáveis se organizam em quatro dimensões — Labor Workforce,
Structure, Incentives e Services —, cada uma com peso declarado na
escala de 1 a 8 e direção declarada, maior/melhor ou menor/melhor,
definidos antes do cálculo. Conduzem o ranking a faixa etária de
18 a 35 anos, o custo do m² e os incentivos fiscais (peso 7),
seguidos de escolaridade, concorrência e disponibilidade de imóveis
(peso 6). A população entra em escala logarítmica com peso 3 de um
total de 79 (3,8%): o filtro já garante escala mínima, a vantagem de
escala é proporcional e não linear, e a capacidade absoluta de
absorção é tratada onde importa, na leitura de saturação que
confronta demanda de contratação e pool elegível sob premissas
declaradas. Universidades, concorrência, imóveis disponíveis,
grandes empresas e voos semanais entram como taxa por 100 mil
habitantes, para a população não ser contada outra vez disfarçada de
atributo. Cada variável é normalizada por min-max para 0 a 100 entre
as candidatas, e o score é a média ponderada resultante — medida
comparativa dentro do conjunto, não nota absoluta de qualidade
urbana. A sensibilidade leave-one-out, que retira uma variável por
vez e recalcula o ranking, verifica se a lista curta depende de um
único critério.

## Resultado nas 20 candidatas

Aplicados filtro, dimensões, pesos e princípios, as três primeiras
posições são Rio de Janeiro (63,8), Florianópolis (56,4) e Maceió
(54,4), seguidas de Brasília (53,9) e Porto Alegre (53,5). As
margens importam tanto quanto a ordem: a quarta colocada está a 0,5
ponto da terceira posição, e a quinta, a 0,9 ponto — distâncias
pequenas, que recomendam tratar o grupo como lista curta para
aprofundamento, e não como veredito. A correlação de Spearman entre
posição e população é de −0,31: cidades maiores tendem a posições
melhores apenas de forma moderada, coerente com um desenho em que a
escala conta uma única vez e os demais critérios medem densidade.

## Etapa de diretoria

A etapa de diretoria é a instância em que o resultado quantitativo
encontra critérios qualitativos de decisão que, por natureza, não
pertencem ao modelo. Nessa etapa, três das maiores cidades do
conjunto — Rio de Janeiro, Brasília e Porto Alegre — foram excluídas
do estudo por decisão qualitativa fundamentada em critérios gerais
de governança da expansão: custo total de ocupação e de operação em
praças consolidadas; concorrência e saturação do mercado de
trabalho; menor poder de negociação de incentivos onde a demanda
por instalação já é alta; complexidade e prazo de instalação;
diversificação geográfica e de risco; e sobreposição estratégica
com o footprint atual. O registro explícito da exclusão, anterior ao
recálculo, mantém auditável a separação entre o que o modelo mede e
o que a diretoria decide.

O score foi então recalculado sobre as 17 candidatas restantes, com
exatamente o mesmo método — mesmos pesos e direções, população em
log com peso 3, contagens por 100 mil habitantes — e normalização
min-max dentro do novo conjunto elegível, o que reescala as notas
sem alterar os atributos das candidatas. O resultado: Florianópolis
(57,6) e Maceió (57,1) formam um par de liderança destacado, seguido
de Goiânia (54,6), Campo Grande (54,1), Teresina (52,7) e Salvador
(52,0). Da terceira à sexta posição, as margens são de 0,5 a 1,4
ponto: um bloco de candidatas praticamente equivalentes no score,
cuja ordem interna é sensível a qualquer variável isolada. A
verificação leave-one-out confirma a leitura: Florianópolis e
Maceió permanecem entre as cinco primeiras nas 16 retiradas;
Goiânia, em 14; Campo Grande, em 12; Teresina e Salvador, em 8 cada;
e a terceira posição é instável entre Goiânia e Campo Grande.

## Comparativo com as cidades atuais

As quatro cidades de presença atual foram pontuadas na mesma escala
das 17 candidatas, sem participar da normalização e sem efeito
classificatório, como régua de referência do que a operação já
conhece: Belo Horizonte (51,9), São Paulo (50,7), Curitiba (50,4) e
Natal (46,4), com população real do IBGE 2025 e demais variáveis
sintéticas rotuladas. As cinco primeiras candidatas pontuam acima da
melhor cidade atual na mesma régua: o pool finalista representa
ganho de atratividade em relação ao footprint existente, e não
apenas reposição de praça. O comparativo também protege a decisão de
escolher uma nova localidade pior, nos critérios declarados, que as
praças já ocupadas.

## Pool de finalistas e recomendação

A decisão posta foi avaliar presencialmente três ou cinco cidades.
O pool de três — Florianópolis, Maceió e Goiânia — custa menos e
decide mais rápido, mas descarta antes da verificação presencial
duas candidatas separadas da terceira posição por margens de 0,5 e
1,9 ponto, com perfis de dimensão que nenhuma das mantidas
reproduz: Campo Grande lidera em Services (79,7) e Teresina lidera
em Incentives (88,8), enquanto Florianópolis e Goiânia são fortes
em Structure e Maceió combina Incentives e Labor Workforce. Cada
finalista chega ao topo por uma combinação distinta de forças —
exatamente o tipo de diferença que a verificação presencial foi
desenhada para discriminar.

A recomendação técnica é o pool de cinco: Florianópolis, Maceió,
Goiânia, Campo Grande e Teresina. O custo de duas visitas
adicionais é pequeno diante do custo de instalar e operar uma nova
localidade por anos; a margem entre a terceira e a quinta posição é
menor que a incerteza das variáveis; e a etapa qualitativa só cumpre
sua função — discriminar o que o modelo não mede — se receber
candidatas que o modelo declarou equivalentes. O ganho é triplo: a
escolha final repousa em fatores verificados em campo, e não em
décimos de score; alternativas reais e documentadas aumentam o poder
de negociação de incentivo, imóvel e prazo em cada praça; e o risco
de arrependimento após a instalação cai de forma desproporcional ao
custo do campo adicional.

## Próxima etapa: verificação em campo

O roteiro de visita presencial às cinco finalistas é o instrumento
da etapa seguinte, governado por três princípios: mesma régua em
todas as cidades, com agenda, checklist, perguntas e critérios de
registro idênticos; evidência antes de impressão, com cada item
classificado como verificado com evidência, verificado por
depoimento, pendente ou não aplicável; e separação entre campo e
decisão, sem fundir as leituras em um número único. A visita, de um
dia e meio a dois dias por cidade, verifica sete dimensões fora do
modelo — política local e estabilidade institucional, incentivos e
regras verificáveis, disponibilidade e custo de imóveis, mercado de
trabalho local, concorrência, infraestrutura e serviços e logística
de acesso — e testa as hipóteses de cada ficha de finalista: onde o
perfil aponta força, confirmar se ela existe no território; onde
aponta fragilidade, medir se ela é contornável por desenho de
instalação, negociação ou faseamento. Critérios de eliminação em
campo são definidos antes da primeira visita, para proteger a
decisão de justificativas construídas depois dela.

Encerrado o campo, a matriz de consolidação compara as cinco
finalistas dimensão a dimensão, sem nota numérica nova, mantendo
visíveis divergências entre depoimentos e entre campo e perfil. A
decisão final combina três leituras, nesta ordem lógica: o score,
que ordena a atratividade e define o pool; a saturação, que verifica
se o pool de recrutamento sustenta demanda e reposição sob premissas
declaradas, atualizadas pelas evidências de campo; e o campo, que
verifica os fatores fora do modelo. A recomendação apresenta a
escolhida, a alternativa imediata e as condições sob as quais a
ordem se inverteria.

## Limitações

- **Dados sintéticos rotulados.** Exceto a população, real e de
  fonte oficial, todas as variáveis são sintéticas, geradas com
  semente fixa 42 e sem correspondência com fatos das cidades
  reais. O estudo demonstra o método sobre a empresa fictícia; não
  afirma nada sobre as localidades nomeadas.
- **Geração das contagens.** As contagens sintéticas crescem de
  forma logarítmica com a população, mais lento que o proporcional;
  expressas como taxa por habitante, resultam negativamente
  correlacionadas com o tamanho e favorecem candidatas menores neste
  exercício. A magnitude da posição das menores deve ser lida com
  essa ressalva.
- **Normalização relativa.** O score é comparativo dentro do
  conjunto: incluir ou retirar candidatas reescala as notas. A
  leitura correta é de ordenação para lista curta, não de índice
  absoluto.
- **Pesos declarados, não estimados.** Os pesos expressam julgamento
  de decisão registrado antes do cálculo; a sensibilidade delimita
  quanto a conclusão depende deles, mas não os valida empiricamente.
- **Fatores aceleradores incompletos.** Sem contratados nas
  candidatas, quantidade, absenteísmo e attrition de agentes locais
  permanecem desenho documentado; em aplicação real, exigiriam
  ajuste de mix antes de entrar no score.
- **Saturação dependente de premissas.** A leitura de capacidade
  vale sob as premissas declaradas de demanda, elegibilidade e
  conversão, e acompanha a análise qualitativa antes da
  recomendação final.

## Conexão com as fases anteriores

As fases anteriores mediram a empresa fictícia por dentro: o
listening descreveu a experiência de quem já está, as coortes
mostraram onde a saída precoce se concentra, o painel juntou as duas
leituras para decisão e o scoring tratou a entrada com validação e
auditoria. A fase 5 faz a pergunta seguinte, de expansão: onde
crescer. O comparativo com as quatro cidades atuais amarra as duas
pontas — a nova localidade é julgada na mesma régua do footprint que
as fases anteriores descreveram — e o pool de cinco finalistas
entrega à verificação presencial uma decisão fundamentada em
critérios, margens e robustez, em vez de uma escolha por carimbo.
