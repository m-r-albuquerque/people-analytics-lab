# Fase 6 — Áreas, hierarquia, metas e bônus: leitura executiva

## Pergunta de decisão

Como transformar a estratégia anual em metas por unidade, resultados
conferíveis e bônus calculado por regra declarada, sem depender de
planilhas paralelas nem de ajustes sem registro? A entrega da fase é
um ciclo único e auditável: estrutura hierárquica definida, metas em
cascata a partir de premissas, template compartilhável para
preenchimento, importação automatizada com validação, motor de
fechamento com faixas e travas, e painel de leitura com acesso por
hierarquia. Cada etapa produz o insumo da seguinte, e nenhuma etapa
reescreve a anterior.

## Premissas

Cinco princípios governam o desenho, declarados antes de qualquer
cálculo. Primeiro, meta nasce em cascata, não por negociação
isolada: a referência corporativa se decompõe por diretoria, área,
gerência de campus e coordenação, com pesos que somam 100% em cada
unidade. Segundo, resultado quantitativo vem de sistema fonte;
preenchimento manual é exceção justificada, nunca o caminho normal.
Terceiro, item qualitativo é avaliação registrada, não impressão
solta: nota sem evidência não entra no fechamento. Quarto, alcance,
pagamento e governança são grandezas distintas: a curva de pagamento
tem piso e teto, e as travas de governança atuam depois da
ponderação, nomeadas unidade a unidade. Quinto, visibilidade segue a
hierarquia: cada papel gestor enxerga apenas a própria unidade e a
respectiva subárvore de subordinados, diretos e indiretos, com a
restrição aplicada na base carregada, antes de qualquer visão,
filtro, ranking ou download.

## Hierarquia e cascata

A empresa fictícia mantém os quatro campi das fases anteriores —
Natal, São Paulo, Curitiba e Belo Horizonte — e as quatro operações:
Atendimento, Vendas, Suporte técnico e Backoffice. A estrutura se
completa com duas áreas de suporte, Pessoas e Cultura e Tecnologia e
Dados, organizadas em quatro diretorias: Operações, Comercial,
Pessoas e Cultura, Tecnologia e Dados. Os níveis são Empresa,
Diretoria, Área, Gerência de campus, Coordenação e Equipe. A base
sintética, gerada com semente fixa, contém 187 unidades, das quais
102 equipes, com papéis gestores identificados por código e
headcount consolidado de baixo para cima. Nenhum nome de pessoa
consta da estrutura: o sistema de metas trata papéis e unidades, não
indivíduos nomeados.

O catálogo quantitativo reúne dez metas com unidade, direção de
leitura e sistema fonte declarados: receita líquida, satisfação do
cliente, qualidade do atendimento, cumprimento de SLA, conversão de
vendas, produtividade, custo por atendimento, turnover até 90 dias,
absenteísmo e clima favorável. Cada área recebe o subconjunto
pertinente à sua operação, com pesos normalizados para 80% do score
da unidade; os 20% restantes pertencem a quatro itens qualitativos,
com 5% cada: liderança e desenvolvimento de pessoas, colaboração
interáreas, inovação e melhoria contínua, conformidade e gestão de
riscos. Metas absolutas, como receita, são repartidas pelo porte do
campus; metas percentuais e de índice partem da referência
corporativa com variação pequena e declarada, para que contextos
distintos não sejam cobrados pelo mesmo número sem mediação. A
cascata gerada contém 843 linhas — 503 metas quantitativas e 340
itens qualitativos — distribuídas por 85 unidades com metas, da
empresa às coordenações.

## Template e importação

O template é o instrumento de campo do ciclo: um único arquivo
compartilhável, com instruções, estrutura de referência, metas
quantitativas, itens qualitativos e dicionário. A legenda de cores
separa as origens: azul para resultado importado de sistema fonte,
somente leitura; amarelo para preenchimento manual de exceção;
laranja para avaliação qualitativa manual; cinza para referência;
branco com fórmula para o resultado final calculado. Células de
referência são protegidas e células de preenchimento ficam
desbloqueadas, com validações de lista e de faixa. Ajuste manual de
resultado quantitativo exige justificativa na mesma linha; nota
qualitativa exige evidência, papel avaliador e data. O template é
gerado a partir das bases do ciclo, de modo que metas distribuídas e
metas consolidadas são as mesmas linhas, sem transcrição.

A importação lê o template preenchido, incorpora o arquivo de
resultados automatizados dos sistemas fonte quando informado e valida
cada linha: identificadores existentes, ausência de duplicidade,
pesos somando 100% por unidade, resultados não negativos, ajuste
manual com justificativa e nota qualitativa completa. Erro em
qualquer linha interrompe a consolidação e o relatório nomeia cada
problema; não existe consolidação parcial silenciosa. A base
consolidada reúne metas quantitativas e itens qualitativos em
formato longo, com a origem registrada resultado a resultado —
sistema fonte, ajuste manual justificado ou avaliação manual. Essa
rastreabilidade permite auditar o fechamento sem reconstruir o
caminho de cada número.

## Motor de bônus e travas

O alcance quantitativo respeita a direção da meta: resultado sobre
meta quando maior é melhor, meta sobre resultado quando menor é
melhor, com teto de leitura em 130%. A nota qualitativa de 1 a 5 é
convertida em alcance pela tabela 40%, 70%, 90%, 105% e 120%. O
fator de pagamento por meta segue curva declarada: abaixo de 80% de
alcance, zero; de 80% a 100%, interpolação de 0,40 a 1,00; de 100% a
130%, de 1,00 a 1,30; acima, permanece 1,30. O fator bruto da unidade
é a média dos fatores ponderada pelos pesos.

Sobre o fator bruto atuam três travas, nesta ordem e registradas por
unidade. A trava corporativa limita o fator a 0,50 quando o alcance
ponderado da empresa fica abaixo de 85%, e a 0,85 entre 85% e 95%: o
bônus de uma unidade não se descola do resultado do conjunto. A
trava de qualidade limita o fator a 0,70 quando o alcance de
qualidade ou SLA fica abaixo de 90%, onde essas metas existem:
resultado financeiro ou de volume não compensa falha crítica de
qualidade. A trava qualitativa reduz o fator à metade quando a média
das notas fica abaixo de 3,0; avaliação qualitativa incompleta
retém o bônus, com status pendente, até a regularização — processo
incompleto não é convertido em estimativa de desempenho. O bônus
calculado é salário mensal sintético vezes doze, vezes o percentual
alvo do nível — 40% para diretoria, 35% para área, 30% para
gerência e 20% para coordenação — vezes o fator final.

## Painel, tela do gestor e acesso por hierarquia

O painel, no mesmo padrão visual do painel da fase 3, apresenta
indicadores do recorte visível, alcance por campus e por área,
alcance médio por meta com o piso de pagamento assinalado, ranking
de unidades, bônus alvo e calculado por nível, unidades com trava e
distribuição das notas qualitativas. Filtros por campus, área e
nível atuam sobre todas as abas, sempre dentro do universo visível
do papel gestor, e o fechamento do recorte visível pode ser baixado
em CSV. A leitura executiva do painel separa alcance, fator e
travas, para que nenhuma redução de bônus apareça sem causa.

A seleção do papel gestor, pelo código da unidade gestora, simula o
login; autenticam os papéis titulares da empresa à coordenação, e
equipes não têm titular nem metas próprias nesta fase. A regra de
acesso precede qualquer renderização: o universo visível é a
subárvore da unidade do papel gestor, e a restrição é aplicada às
bases de fechamento e de metas no momento da carga, de modo que
agregações, rankings e downloads já nascem restritos. Unidade fora
da subárvore não é apenas escondida da interface: não entra em
nenhuma visão. A tela individual de uma unidade passa por
verificação explícita de acesso antes de exibir metas, resultados,
alcances, itens qualitativos, travas e fator de bônus; fora da
subárvore, a resposta é negação sem exibição de dado, inclusive sem
confirmar detalhes da unidade solicitada.

Dentro do universo visível, a navegação segue a granularidade da
hierarquia: árvore de subordinados com indentação por profundidade,
caminho da unidade do papel gestor até a unidade selecionada sem
expor ancestrais acima do papel, tela individual por gestor com o
detalhe completo das metas quantitativas e dos itens qualitativos, e
visão consolidada dos subordinados diretos e indiretos, com alcance
médio por nível e fechamento baixável restrito à subárvore. Equipes
aparecem na árvore para headcount e contexto operacional, com a
indicação de que a cascata para na coordenação responsável. A regra
é lógica pura sobre a tabela de estrutura, isolada da interface e
coberta por teste automatizado do permitido — própria unidade,
subordinado direto e indireto — e do negado — unidade pai, irmã, de
outra diretoria e inexistente —, além do filtro aplicado às bases
do painel.

## Fechamento sintético

No fechamento sintético gerado, o alcance ponderado da empresa é de
100,3%, com 84 unidades elegíveis a bônus, fator final médio de
0,919, bônus total calculado de R$ 3.210.019,63 sobre alvo de
R$ 3.472.188,60, 8 unidades com alguma trava aplicada, cada uma com
causa nomeada, e nenhuma unidade pendente por avaliação qualitativa
incompleta. O alcance médio por campus ordena Belo Horizonte
(101,6%) e São Paulo (101,5%) à frente, Curitiba (100,5%) em
posição intermediária e Natal (97,3%) por último.

A leitura do fechamento separa três coisas que costumam se misturar:
alcance, fator de pagamento e travas de governança. Alcance acima de
100% não paga proporcionalmente sem limite, porque a curva tem teto;
alcance abaixo de 80% em uma meta não é compensado pelas demais
naquela meta, porque o piso zera o fator dela antes da ponderação.
As travas atuam depois da ponderação e ficam registradas unidade a
unidade, de modo que qualquer redução em relação ao fator bruto tem
causa nomeada: resultado corporativo, qualidade crítica ou avaliação
qualitativa. É por isso que alcance da empresa acima de 100% convive
com fator final médio abaixo de 1,00: o sistema paga desempenho
ponderado dentro de regras declaradas, não a média dos alcances.

## Limitações

- **Dados sintéticos rotulados.** Estrutura, metas, resultados,
  salários e bônus são sintéticos, gerados com semente fixa e
  efeitos plantados declarados; valores monetários são de exercício.
- **Parâmetros declarados, não estimados.** Pesos, curva de
  pagamento e travas são desenho declarado; em ciclo real, pertencem
  à governança de remuneração e devem ser aprovados antes da
  distribuição das metas.
- **Template sem controle de acesso.** A proteção organiza o
  preenchimento, sem senha; não substitui controle de acesso,
  versionamento nem trilha de auditoria do arquivo compartilhado.
- **Julgamento qualitativo.** A avaliação depende de evidência
  registrada; o sistema valida presença e formato, não a qualidade
  do julgamento.
- **Cascata até a coordenação.** Metas de equipe não entram no
  fechamento de bônus desta fase; equipes constam da estrutura para
  headcount e contexto operacional.
- **Login simulado.** A seleção do papel gestor no painel simula o
  login para fins do exercício; não é autenticação. Em ambiente
  real, identidade, vínculo com a unidade gestora e a restrição por
  subárvore pertencem ao servidor e à trilha de auditoria de acesso,
  não à interface.

## Conexão com as fases anteriores

As fases anteriores mediram a empresa fictícia e prepararam decisões
sobre ela: o listening descreveu a experiência de quem já está, as
coortes mostraram onde a saída precoce se concentra, o painel juntou
as duas leituras, o scoring tratou a entrada com validação e
auditoria, e o estudo de localidades definiu onde crescer. A fase 6
fecha o circuito de gestão sobre a mesma empresa: fenômenos medidos
nas fases analíticas viram metas do catálogo — turnover até 90 dias,
absenteísmo e clima favorável —, e o fechamento enxerga, no alcance
por campus, a mesma ordenação que coortes e scoring já haviam
mostrado, com Natal sob maior pressão e Belo Horizonte e São Paulo
à frente. A coerência entre fases é intencional: o sistema de metas
não inventa uma empresa nova a cada ciclo, governa a que as análises
descreveram — com regra declarada antes do cálculo, causa nomeada
para cada redução e visibilidade restrita à linha hierárquica
responsável.
