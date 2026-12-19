# Fase 6 — Áreas, hierarquia, metas e controle de bônus

## Pergunta de decisão

Como transformar a estratégia anual em metas por unidade, resultados
conferíveis e bônus calculado por regra declarada, sem depender de
planilhas paralelas nem de ajustes sem registro?

A fase responde com um ciclo único: estrutura hierárquica definida,
metas em cascata a partir de premissas, template compartilhável para
preenchimento, importação automatizada com validação, motor de
fechamento com faixas e travas, e painel de leitura. Cada etapa produz
o insumo da seguinte, e nenhuma etapa reescreve a anterior.

## Premissas de partida

Cinco princípios governam o desenho, declarados antes de qualquer
cálculo:

1. **Meta nasce em cascata, não por negociação isolada.** A referência
   corporativa se decompõe por diretoria, área, gerência de campus e
   coordenação, com pesos que somam 100% em cada unidade.
2. **Resultado quantitativo vem de sistema fonte.** Preenchimento
   manual é exceção justificada, nunca o caminho normal.
3. **Item qualitativo é avaliação registrada, não impressão solta.**
   Nota sem evidência não entra no fechamento.
4. **Alcance, pagamento e governança são grandezas distintas.** A
   curva de pagamento tem piso e teto; travas de governança atuam
   depois da ponderação e ficam nomeadas unidade a unidade.
5. **Visibilidade segue a hierarquia.** Cada papel gestor enxerga
   apenas a própria unidade e a respectiva subárvore de subordinados,
   diretos e indiretos. Detalhe de meta, resultado e bônus é
   informação de gestão da linha hierárquica responsável, não de
   consulta irrestrita: unidade pai, irmã ou de outra diretoria está
   fora do universo visível, e a restrição é aplicada na base
   carregada, antes de qualquer visão, filtro, ranking ou download.

## Estrutura hierárquica

A empresa fictícia mantém os quatro campi das fases anteriores —
Natal, São Paulo, Curitiba e Belo Horizonte — e as quatro operações:
Atendimento, Vendas, Suporte técnico e Backoffice. A estrutura se
completa com duas áreas de suporte, Pessoas e Cultura e Tecnologia e
Dados, organizadas em quatro diretorias: Operações, Comercial,
Pessoas e Cultura, Tecnologia e Dados.

Os níveis são Empresa, Diretoria, Área, Gerência de campus,
Coordenação e Equipe. Operações e Pessoas e Cultura existem nos
quatro campi; Tecnologia e Dados, em três. A base sintética gerada
com semente fixa contém 187 unidades, das quais 102 equipes, com
papéis gestores identificados por código, headcount consolidado de
baixo para cima e modo de trabalho predominante por área. Nenhum nome
de pessoa consta da estrutura: o sistema de metas trata papéis e
unidades, não indivíduos nomeados.

## Cascata de metas

O catálogo quantitativo reúne dez metas com unidade, direção de
leitura e sistema fonte declarados: receita líquida, satisfação do
cliente, qualidade do atendimento, cumprimento de SLA, conversão de
vendas, produtividade, custo por atendimento, turnover até 90 dias,
absenteísmo e clima favorável. Cada área recebe o subconjunto
pertinente à sua operação, com pesos brutos normalizados para 80% do
score da unidade. Os 20% restantes pertencem a quatro itens
qualitativos, com 5% cada: liderança e desenvolvimento de pessoas,
colaboração interáreas, inovação e melhoria contínua, conformidade e
gestão de riscos.

Metas absolutas, como receita, são repartidas pelo porte do campus;
metas percentuais e de índice partem da referência corporativa com
variação pequena e declarada, para que contextos distintos não sejam
cobrados pelo mesmo número sem mediação. A cascata gerada contém 843
linhas: 503 metas quantitativas e 340 itens qualitativos, distribuídas
por 85 unidades com metas, da empresa às coordenações.

## Template de compartilhamento e preenchimento

O template é o instrumento de campo do ciclo: um único arquivo
compartilhável, com instruções, estrutura de referência, metas
quantitativas, itens qualitativos e dicionário. A legenda de cores
separa as origens: azul para resultado importado de sistema fonte,
somente leitura; amarelo para preenchimento manual de exceção;
laranja para avaliação qualitativa manual; cinza para referência;
branco com fórmula para o resultado final calculado.

Células de referência são protegidas e células de preenchimento ficam
desbloqueadas, com validações de lista e de faixa. Ajuste manual de
resultado quantitativo exige justificativa na mesma linha; nota
qualitativa exige evidência, papel avaliador e data. O template é
gerado a partir das bases do ciclo, de modo que metas distribuídas e
metas consolidadas são as mesmas linhas, sem transcrição.

## Importação automatizada

A importação lê o template preenchido, incorpora o arquivo de
resultados automatizados dos sistemas fonte quando informado e valida
cada linha: identificadores existentes, ausência de duplicidade,
pesos somando 100% por unidade, resultados não negativos, ajuste
manual com justificativa e nota qualitativa completa. Erro em
qualquer linha interrompe a consolidação e o relatório nomeia cada
problema; não existe consolidação parcial silenciosa.

A base consolidada reúne metas quantitativas e itens qualitativos em
formato longo, com a origem registrada resultado a resultado: sistema
fonte, ajuste manual justificado ou avaliação manual. Essa
rastreabilidade é o que permite auditar o fechamento sem reconstruir
o caminho de cada número.

## Motor de metas e bônus

O alcance quantitativo respeita a direção da meta: resultado sobre
meta quando maior é melhor, meta sobre resultado quando menor é
melhor, com teto de leitura em 130%. A nota qualitativa de 1 a 5 é
convertida em alcance pela tabela 40%, 70%, 90%, 105% e 120%.

O fator de pagamento por meta segue curva declarada: abaixo de 80% de
alcance, zero; de 80% a 100%, interpolação de 0,40 a 1,00; de 100% a
130%, de 1,00 a 1,30; acima, permanece 1,30. O fator bruto da unidade
é a média dos fatores ponderada pelos pesos.

Sobre o fator bruto atuam três travas, nesta ordem e registradas por
unidade:

1. **Trava corporativa.** Alcance ponderado da empresa abaixo de 85%
   limita o fator a 0,50; entre 85% e 95%, limita a 0,85. O bônus de
   uma unidade não se descola do resultado do conjunto.
2. **Trava de qualidade.** Alcance de qualidade ou SLA abaixo de 90%
   limita o fator a 0,70, onde essas metas existem. Resultado
   financeiro ou de volume não compensa falha crítica de qualidade.
3. **Trava qualitativa.** Média das notas abaixo de 3,0 reduz o fator
   à metade. Avaliação qualitativa incompleta retém o bônus, com
   status pendente, até a regularização: processo incompleto não é
   convertido em estimativa de desempenho.

O bônus calculado é salário mensal sintético vezes doze, vezes o
percentual alvo do nível — 40% para diretoria, 35% para área, 30%
para gerência e 20% para coordenação — vezes o fator final. Valores
monetários são sintéticos e servem ao exercício.

## Fechamento do exercício

No fechamento sintético gerado, o alcance ponderado da empresa é de
100,3%, com 84 unidades elegíveis a bônus, fator final médio de 0,919
e 8 unidades com alguma trava aplicada, cada uma com causa nomeada.
O alcance médio por campus ordena Belo Horizonte e São Paulo à
frente, Curitiba em posição intermediária e Natal por último, em
coerência com a pressão de turnover precoce e absenteísmo observada
nas fases de coortes e de scoring sobre a mesma empresa fictícia. A
coerência entre fases é intencional: o sistema de metas enxerga, no
fechamento, os mesmos fenômenos que as fases analíticas mediram na
operação.

## Painel de metas

O painel, no mesmo padrão visual do painel da fase 3, apresenta
indicadores do recorte visível, alcance por campus e por área, alcance
médio por meta com o piso de pagamento assinalado, ranking de
unidades, bônus alvo e calculado por nível, unidades com trava e
distribuição das notas qualitativas. Filtros por campus, área e nível
atuam sobre todas as abas, sempre dentro do universo visível do papel
gestor, e o fechamento do recorte visível pode ser baixado em CSV. A
leitura executiva do painel separa alcance, fator e travas, para que
nenhuma redução de bônus apareça sem causa.

## Acesso por hierarquia e tela do gestor

A seleção do papel gestor, pelo código da unidade gestora, simula o
login: em ambiente real, a identidade viria da autenticação
corporativa e o vínculo com a unidade seria resolvido no servidor.
Autenticam os papéis titulares da empresa à coordenação; equipes não
têm titular nem metas próprias nesta fase e não autenticam.

A regra de acesso é uma só e precede qualquer renderização: o
universo visível é a subárvore da unidade do papel gestor. A
restrição é aplicada às bases de fechamento e de metas no momento da
carga, de modo que agregações, rankings e downloads já nascem
restritos — unidade fora da subárvore não é apenas escondida da
interface, não entra em nenhuma visão. A tela individual de uma
unidade passa por verificação explícita de acesso antes de exibir
metas, resultados, alcances, itens qualitativos, travas e fator de
bônus; fora da subárvore, a resposta é negação sem exibição de dado,
inclusive sem confirmar detalhes da unidade solicitada.

Dentro do universo visível, a navegação segue a granularidade da
hierarquia: árvore de subordinados com indentação por profundidade,
caminho da unidade do papel gestor até a unidade selecionada sem
expor ancestrais acima do papel, tela individual por gestor com o
detalhe completo das metas quantitativas e dos itens qualitativos, e
visão consolidada dos subordinados diretos e indiretos, com alcance
médio por nível e fechamento baixável restrito à subárvore. Equipes
aparecem na árvore para headcount e contexto operacional, com a
indicação de que a cascata para na coordenação responsável.

A regra é lógica pura sobre a tabela de estrutura, isolada da
interface e coberta por teste automatizado do permitido — própria
unidade, subordinado direto e indireto — e do negado — unidade pai,
irmã, de outra diretoria e inexistente —, além do filtro aplicado às
bases do painel.

## Limitações honestas

- Dados 100% sintéticos, com semente fixa e efeitos plantados
  declarados; salários e bônus são valores de exercício.
- Pesos, curva de pagamento e travas são desenho declarado, não
  parâmetros estimados; em ciclo real, pertencem à governança de
  remuneração e devem ser aprovados antes da distribuição das metas.
- A proteção do template organiza o preenchimento, sem senha; não
  substitui controle de acesso, versionamento nem trilha de auditoria
  do arquivo compartilhado.
- A avaliação qualitativa depende de evidência registrada; o sistema
  valida presença e formato, não a qualidade do julgamento.
- Metas de equipe não entram no fechamento de bônus desta fase; a
  cascata para no nível de coordenação, e equipes constam da
  estrutura para headcount e contexto operacional.
- A seleção do papel gestor no painel simula o login para fins do
  exercício; não é autenticação. Em ambiente real, identidade,
  vínculo com a unidade gestora e a restrição por subárvore pertencem
  ao servidor e à trilha de auditoria de acesso, não à interface.

## Como rodar

Dependências além das fases anteriores: `openpyxl`, para o template.

```text
0. pip install openpyxl
1. python python/gerar_estrutura_metas.py
2. python python/gerar_template.py
3. python python/gerar_template.py --exemplo
4. python python/importar_template.py template/template_metas_exemplo.xlsx --resultados dados/resultados_automatizados.csv
5. python python/motor_metas_bonus.py
6. python python/testar_fase6.py
7. python python/testar_acesso_gestor.py
8. streamlit run python/painel_metas.py
```

O passo 3 gera o exemplo preenchido que exercita o ciclo de ponta a
ponta; no ciclo real, o passo 4 recebe o template distribuído e
preenchido pelas áreas.
