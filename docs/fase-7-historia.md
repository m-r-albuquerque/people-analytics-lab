# Ouvir, medir, agir sem vetar

## A história de um sistema de pessoas reconstruído do zero — em seis atos

*Documento narrativo principal do people-analytics-lab. Dados sintéticos, empresa fictícia, método real. Cada número desta história pode ser refeito a partir das leituras, dos scripts e dos painéis das fases correspondentes.*

**O fio:** ouvir antes de concluir. Medir sem se enganar. Agir sem punir. Crescer com critério. Pagar com regra clara.

---

## Sumário

- **Prólogo — Dezessete anos, uma empresa fictícia**
- **Ato I — Ouvir.** O que as pessoas estão dizendo — e quem não respondeu?
- **Ato II — Medir.** Onde a saída precoce realmente se concentra?
- **Ato III — Ver junto.** Experiência e comportamento contam a mesma história?
- **Ato IV — Agir sem vetar.** Como usar um modelo sem transformar risco em sentença?
- **Ato V — Crescer.** Onde expandir sem deixar o tamanho decidir sozinho?
- **Ato VI — Governar.** Como pagar pelo resultado sem regra criada depois?
- **Epílogo — O que fica.** As cinco recusas, as limitações declaradas e os caminhos de leitura.

---

## Prólogo — Dezessete anos, uma empresa fictícia

Durante 17 anos, operei o sistema que ouve as pessoas de uma empresa grande e tenta entender, a tempo, por que elas saem. Pesquisas de clima com milhares de respostas. Safras de contratação acompanhadas mês a mês. Modelos de risco. Estudos de onde abrir a próxima unidade. Metas em cascata e o fechamento de bônus no fim do ano. Foi um trabalho de bastidor, feito de planilhas, prazos e reuniões em que um número precisava sustentar uma decisão na frente de quem decide.

Este projeto reconstrói esse sistema do zero, com dados sintéticos e ferramentas atuais. A empresa é fictícia — quatro campi, quatro operações, pessoas que não existem. Os dados também: foram gerados com efeitos plantados de propósito, para que cada análise pudesse ser conferida contra uma verdade conhecida. Nada aqui afirma algo sobre uma empresa ou uma cidade real, e essa declaração não é uma ressalva tímida. É o pacto de leitura.

O que não é fictício é o modo de trabalhar. Ouvir antes de concluir, inclusive quem não respondeu à pesquisa. Medir a saída precoce sem se enganar com safra que ainda não teve tempo de sair. Usar um modelo para acompanhar quem precisa de apoio, nunca para vetar quem quer entrar. Recusar a cidade vencedora automática quando a margem entre candidatas é menor que a incerteza das variáveis. Declarar a regra do bônus antes do ano começar, e nomear a causa de cada redução no fim dele.

São seis atos: ouvir, medir, ver junto, agir sem vetar, crescer e governar. Cada um responde a uma pergunta de gestão com os números que a pergunta merece — nem mais precisos do que os dados permitem, nem menos honestos do que a decisão exige. Quem tiver vinte minutos, lê a história inteira. Quem tiver três, lê o mapa. Quem quiser o detalhe, encontra em cada ato a porta para a fase correspondente: a leitura, o código e o painel estão todos no repositório, e cada número desta história pode ser refeito a partir deles.

Há uma tensão honesta atravessando os seis atos, e ela não precisou ser fabricada. Em cada ato, o caminho fácil existia. Ouvir só quem respondeu. Comparar safras sem janela completa. Montar o painel que confirma a análise sem reproduzi-la. Vetar o candidato de score alto. Coroar a maior cidade. Ajustar o bônus no fim do ciclo. O diferencial que este documento quer mostrar não é a ferramenta. É a recusa sistemática do atalho — porque é isso que uma vida de trabalho ensina, e os atos provam em vez de declarar.

> **Leitura do prólogo —** Se o tempo for curto, leia o Ato IV. É o coração moral e técnico do projeto. Se houver vinte minutos, leia na ordem: cada ato muda a pergunta do seguinte.

---

## Ato I — Ouvir

*Fase 1 — listening. A pergunta: o que as pessoas estão dizendo — e quem não respondeu?*

Toda operação de pessoas começa, ou deveria começar, ouvindo. A pesquisa de clima é o instrumento clássico: pergunta-se em escala, agrega-se por campus, por área, por tempo de casa, e apresenta-se um número que pretende resumir como as pessoas estão. O problema é que esse número carrega um silêncio dentro dele. Quem não respondeu não aparece na média — e quem não responde, em geral, não é uma amostra aleatória de quem respondeu. Pode ser justamente quem está mais distante, mais cansado, mais perto da porta.

Por isso a primeira pergunta deste ato não é "qual é o clima?". É anterior: quem respondeu, quem faltou, e o que a ausência faz com a média? Ouvir bem começa por medir a própria escuta.

A base sintética desta fase tem 6.000 respondentes, distribuídos por quatro campi, respondendo a cinco blocos de perguntas. É uma escala parecida com a das pesquisas reais que operei: grande o bastante para recortes, pequena o bastante para que cada recorte precise de cuidado estatístico. E o primeiro achado já separa os campi. Belo Horizonte registra bem-estar de 3,82 e pertencimento de 3,81. Natal registra 3,67 e 3,65 nos mesmos blocos. No indicador favorável, a distância é de 65,2% contra 58,0%.

Número sozinho, porém, não decide nada. A pergunta seguinte é se essa diferença é real ou ruído de amostra. As margens de erro são de 3,2 pontos percentuais em um campus e 2,1 no outro — intervalos que não se sobrepõem. A diferença de experiência entre Belo Horizonte e Natal não é flutuação de quem calhou de responder. É um padrão que pede explicação, e que os atos seguintes vão reencontrar pelo comportamento: quem sai cedo, onde sai, em que modo de trabalho.

> **Evidência —** Favorável de 65,2% em Belo Horizonte contra 58,0% em Natal, com margens de erro de 3,2 e 2,1 pontos. Intervalos que não se sobrepõem: diferença que não é ruído de amostra.

Antes de qualquer média virar apresentação, a base passa por um pipeline em camadas — raw, staging, mart — em que cada transformação é registrada e reproduzível. Sobre essa estrutura aplica-se o raking: uma ponderação que corrige a composição de quem respondeu para que ela se pareça com a composição de quem deveria ter respondido. Os pesos resultantes variam de 0,61 a 1,97. Esse intervalo conta uma história própria: há grupos sub-representados que precisam pesar quase o dobro para serem ouvidos na proporção certa, e grupos sobre-representados cuja voz, sem correção, falaria mais alto que o tamanho deles. Ignorar isso é ouvir só quem respondeu — a primeira recusa deste projeto.

O segundo cuidado é o anonimato. Células pequenas são suprimidas com um n mínimo de 30 respondentes: abaixo disso, o recorte não é exibido, porque um número sobre poucas pessoas deixa de ser estatística e vira identificação. Nesta base, a regra foi implementada mesmo sem disparar. Isso é deliberado. Proteção de anonimato não se improvisa depois que alguém reconheceu um colega num gráfico; ela nasce com o instrumento, antes do primeiro resultado.

O que este ato sustenta, então, não é um ranking de campi. É uma disciplina: ouvir é medir, inclusive a própria escuta. A experiência declarada aponta um campus mais frágil. A pergunta que fica é se o comportamento confirma — se as pessoas de Natal não só declaram uma experiência pior, mas também saem mais cedo. É a pergunta do Ato II.

> **Porta aberta —** Quem não respondeu à última pesquisa da sua operação — e o que a ausência fez com a média que foi apresentada? Para aprofundar: a leitura da fase 1, o dicionário de dados e o checklist de LGPD do listening estão no repositório, com o pipeline e a ponderação reproduzíveis.

---

## Ato II — Medir

*Fase 2 — coortes. A pergunta: onde a saída precoce realmente se concentra?*

Todo mundo sabe que "o turnover está alto". Quase ninguém sabe onde ele mora. A frase genérica produz a resposta genérica: um programa para a empresa inteira, caro, difuso, impossível de avaliar. Medir, neste ato, significa trocar a frase pelo mapa: em que modo de trabalho, em que campus, em que faixa de salário de entrada a saída precoce se concentra.

Antes do primeiro número, um cuidado que decide se a medida é medida ou ilusão: a censura à direita. Uma safra contratada há pouco tempo parece reter mais simplesmente porque ainda não teve tempo de sair. Comparar uma safra recente com uma antiga, sem janela completa de observação, é comparar quem já enfrentou o risco inteiro com quem enfrentou só o começo dele. A regra aqui é simples e inegociável: só entra na comparação quem teve a janela completa para sair. É a segunda recusa do projeto — não comparar safra sem janela.

Com essa regra, a base reúne 8.000 admissões sintéticas, com retenção de 75,3% em 90 dias. Um quarto das pessoas, aproximadamente, não completa o primeiro trimestre. A pergunta é onde esse quarto está.

O maior divisor é o modo de trabalho. A saída precoce é de 28,6% no presencial contra 19,9% no remoto — uma diferença de 8,7 pontos percentuais, com intervalo de confiança de 95% entre 6,2 e 11,2 pontos. O intervalo inteiro está longe de zero: não é ruído, é estrutura. As curvas de sobrevivência em 90 dias contam a mesma história por outro ângulo: 71,4% no presencial, 78,7% no híbrido, 79,8% no remoto. A curva do presencial se descola cedo e não volta.

O segundo divisor é o campus. Natal registra saída precoce de 28,2%, contra 22,8% de São Paulo. É o mesmo campus que o listening apontou com a pior experiência declarada. Experiência e comportamento, medidos por instrumentos diferentes, apontam para o mesmo lugar — e isso vale mais que qualquer um dos dois isolado.

O terceiro divisor é a faixa de entrada. Quem entra ganhando até R$ 1.900 sai cedo em 30,2% dos casos, contra 22,9% acima dessa faixa. A saída precoce mora onde a experiência de entrada é mais frágil: trabalho presencial, campus com pior clima declarado, salário de entrada mais baixo. Não é um fenômeno difuso da "geração" ou do "mercado". É concentrado, nomeável e, portanto, tratável.

> **Evidência —** Saída precoce de 28,6% no presencial contra 19,9% no remoto: diferença de 8,7 pontos, com intervalo de confiança de 95% de [6,2; 11,2]. Natal, 28,2% contra 22,8% de São Paulo. Até R$ 1.900, 30,2% contra 22,9%.

Convém dizer o que esses números não dizem. Eles não dizem que o trabalho presencial causa a saída, nem que aumentar salário resolve. São associações medidas com cuidado, em dados sintéticos com efeitos plantados — servem para mostrar onde olhar e como medir, não para decretar causa. A honestidade sobre esse limite não enfraquece o ato; é o que permite confiar no mapa.

O mapa, por sua vez, cria um problema novo. Análise boa que vive em arquivo pessoal morre com a memória de quem a fez. Se a gestão não enxerga, todo mês, o mesmo número que a análise viu, cada reunião recomeça do zero — e cada área traz a sua versão da verdade. É o problema do Ato III.

> **Porta aberta —** Na sua operação, a saída precoce está espalhada ou concentrada — e a comparação entre safras respeita a janela completa de observação? Para aprofundar: a leitura da fase 2, as curvas de Kaplan-Meier e o script de coortes estão no repositório.

---

## Ato III — Ver junto

*Fase 3 — painel. A pergunta: experiência e comportamento contam a mesma história?*

Há um momento, em todo sistema de pessoas, em que a análise precisa sair da mão de quem a fez e entrar na rotina de quem decide. Esse momento costuma falhar de um jeito silencioso: o painel nasce bonito, com gráficos novos, e ninguém confere se ele reproduz os números que a análise original encontrou. Meses depois, painel e análise contam histórias diferentes, e a organização escolhe a que confirma a opinião de quem está na sala.

A regra deste ato é anterior a qualquer gráfico: painel que não reproduz a análise é decoração. Por isso a fase constrói um mart em estrela, com duas tabelas fato e dimensões conformadas, reunindo listening e coortes no mesmo modelo. Experiência declarada e comportamento observado passam a responder às mesmas perguntas, com as mesmas definições de campus, modo de trabalho e janela.

A conferência é direta. O painel reproduz exatamente os números do Ato II: saída precoce de 28,6% no presencial, 21,1% no híbrido e 19,9% no remoto; 28,2% em Natal contra 22,8% em São Paulo; retenção de 75,3% em 90 dias. Não aproximadamente. Exatamente. É essa igualdade que autoriza a gestão a olhar o painel como se estivesse olhando a análise — porque está.

> **Evidência —** O painel reproduz o Ato II número a número: 28,6%, 21,1% e 19,9% por modo de trabalho; 28,2% contra 22,8% por campus; retenção de 75,3%. Conferência antes de confiança.

Dois cuidados sustentam essa igualdade. O primeiro: a censura é regra do modelo, não do gráfico. A janela completa de observação, decidida no Ato II, mora na estrutura dos dados; nenhum filtro de tela consegue, por descuido, comparar safra incompleta com safra completa. Cuidado que depende da memória de quem clica não é cuidado, é sorte. O segundo: as medidas são versionadas em arquivo legível, auditáveis linha a linha. Quem discordar de uma definição pode apontar a linha exata da discordância, em vez de disputar o gráfico inteiro.

E há uma ressalva declarada na própria tela, não escondida em nota técnica. O cruzamento entre listening e coortes compara quatro campi. Quatro pontos são um padrão para olhar, não uma prova estatística. A ordenação dos campi se repete nos dois instrumentos, e isso merece atenção de gestão; transformar quatro observações em coeficiente com aura de ciência seria exatamente o tipo de precisão falsa que este projeto recusa. A ressalva aparece onde o número aparece, na mesma voz.

[![Página Listening × coortes do painel Power BI da Fase 3: favorável de bem-estar por campus, respondentes e margem de erro, e dispersão entre favorável e turnover até 90 dias nos quatro campi](../powerbi/capturas/pagina-3-listening-x-coortes.png)](../powerbi/README.md)

*Listening × coortes no painel da Fase 3 (dados sintéticos): a escuta por campus ao lado do turnover até 90 dias. Quatro campi são um padrão para olhar, não uma prova estatística; escuta (6.000 respondentes) e coorte (7.357 admissões com janela completa) são universos distintos e as bases nunca são somadas.*

Ver junto muda o que é possível fazer depois. Com experiência e comportamento no mesmo modelo, pontuar risco de saída, mapear território para expansão e governar metas deixam de ser projetos que recomeçam do zero a cada pergunta. Viram perguntas novas sobre uma base que já se sustenta. A primeira dessas perguntas é a mais delicada de todas — e é o ato central.

> **Porta aberta —** O painel que a sua gestão olha reproduz, número a número, a análise que o originou — ou já virou uma segunda versão da verdade? Para aprofundar: a leitura da fase 3, o modelo do mart e as medidas versionadas estão no repositório, junto do painel.

---

## Ato IV — Agir sem vetar

*Fase 4 — score de turnover em 90 dias. A pergunta: como usar um modelo sem transformar risco em sentença?*

Este é o ato central do projeto, e o mais longo, porque concentra a tensão que os outros atos preparam. Medir onde a saída precoce se concentra é trabalho de análise. Pontuar, pessoa a pessoa, quem tem maior propensão a sair cedo é trabalho de outra natureza: a partir daí, um número passa a acompanhar gente de verdade na entrada da empresa. A pergunta que decide se esse modelo ajuda ou machuca não é técnica. É esta: o que acontece com quem o modelo aponta?

A resposta fácil existia, e foi recusada. Score alto, candidato barrado. É a terceira recusa do projeto, e a mais importante: não vetar pelo score. O que se construiu em vez disso é um instrumento de acompanhamento — uma fila de apoio nos primeiros 90 dias, com capacidade declarada — e cada decisão técnica deste ato serve a essa escolha.

A decisão é tomada no dia da admissão, só com o que se sabe nela: campus, operação, modo de trabalho, escolaridade e faixa salarial de entrada. O desfecho é turnover em 90 dias (desligamento até 90 dias após a admissão), e só entra na medida quem teve a janela completa para sair — a mesma regra de censura do Ato II. Nada de informação que só existiria depois, como desempenho, faltas ou avaliação do gestor: modelo que usa o futuro para prever o futuro não prevê nada, vaza. Vazamento é o atalho silencioso desta etapa, e ele foi fechado na origem, na seleção das variáveis.

O desenho temporal separa três safras que não se tocam. O modelo treina nas admissões de 2023 (n=2.624) e só poderia existir em 1º de abril de 2024, quando os rótulos de 90 dias daquela safra completam. O limiar que separa as faixas da fila vem da safra seguinte, abril a dezembro de 2024 (n=2.012), usando só os scores, sem olhar os desfechos dela, e congela em 31 de dezembro de 2024. A operação, onde tudo é medido, é a safra de janeiro a 2 de outubro de 2025 (n=2.056 com janela completa). Entre treino e operação há um embargo de 90 dias por construção, verificável pelas datas. A consequência é simples de enunciar e difícil de fingir: o teste nunca escolhe o próprio limiar, porque na admissão real o limiar precisa já existir.

O resultado, sem enfeite: AUC de 0,577 fora da amostra temporal (IC95 0,549–0,605), captura de 26,2% dos casos de turnover no top 20% da fila, lift de 1,31 e calibração boa (ECE 0,015). É um sinal modesto, e a pergunta seguinte é se ele é modesto por falta de algoritmo ou por falta de sinal. Como os dados são sintéticos e o gerador é documentado, dá para pontuar a mesma safra com o risco verdadeiro plantado: esse oráculo faz AUC de 0,577 e captura os mesmos 26,2%. O modelo já está no teto do sinal que as variáveis de admissão carregam. Não falta algoritmo; falta sinal — e quem promete mais que isso, com variáveis de admissão, está vendendo certeza que os dados não têm.

Um modelo mais complexo foi testado como régua: gradient boosting, com AUC de 0,554 e calibração pior (ECE 0,066), sem ganho sobre a regressão logística explicável. Fica o modelo que se consegue explicar para um gestor, para um auditor e, se preciso, para a própria pessoa pontuada. Complexidade que não entrega desempenho é só custo de explicação — e, num instrumento que toca a entrada de pessoas na empresa, explicação não é luxo. É requisito.

> **Evidência —** Três safras disjuntas com embargo de 90 dias; AUC de 0,577 e captura de 26,2% no top 20%, iguais aos do oráculo com o risco verdadeiro. Gradient boosting em 0,554, sem ganho: fica o modelo explicável.

[![Visual-assinatura da Fase 4: teto do sinal com AUC 0,577 do modelo e do oráculo, decisão na mesma capacidade com 11,24 casos capturados por 100 e linha do tempo das três safras com embargo](../fase-4/visuais/visual-assinatura-fase-4.png)](../fase-4/README.md)

*Fase 4 em um quadro (dados sintéticos): modelo e oráculo no mesmo AUC de 0,577; na mesma capacidade, regra simples com 11,33 e score com 11,24 casos capturados por 100 admissões, empate declarado; três safras disjuntas com embargo de 90 dias.*

Até aqui, técnica. A pergunta que decide o desenho é operacional: com a mesma capacidade de acompanhamento — cerca de 72 check-ins por 100 admissões, 70,9 exibidos já descontado o grupo de controle —, a fila ordenada pelo score captura mais casos de turnover que as alternativas? A comparação é feita na mesma capacidade, porque comparar filas de tamanhos diferentes é comparar orçamentos, não modelos. A fila do score captura 11,24 casos por 100 admissões. Uma regra simples declarada, presencial e faixa até R$ 1.900 primeiro, captura 11,33. O oráculo em ranking global, 11,09. A fila aleatória esperada, 9,65.

Score e regra simples empatam na prática nesta safra: a diferença é de 0,10 caso por 100, cerca de duas pessoas. O empate é declarado na mesma página do resultado, sem declarar vitória do score. Isso não torna o score inútil; muda o que ele vale. O valor aqui não é capturar mais que a regra — é ordenação fina dentro da fila, calibração que permite falar em risco absoluto, limiar rastreável até a safra que o gerou e uma regra de uso que pode ser auditada. Um modelo que empata com a regra simples e diz que empatou vale mais que um modelo que vence no slide porque a comparação foi montada para ele vencer.

A auditoria da regra de uso mostra onde o apoio se concentra. Com o limiar global herdado da safra anterior, a sinalização alta alcança 43,8% das admissões de Natal e 34,5% das do presencial, contra 3,5% das do remoto: a concentração segue o risco absoluto medido nos atos anteriores. A alternativa de igualar a cobertura, com faixas dentro de cada recorte campus × modo, foi precificada na mesma capacidade: capturaria 10,26 casos por 100, ou seja, 0,97 caso capturado por 100 a menos que o limiar global. Cobertura igualada não é risco igualado, e o preço de igualar é declarado. A escolha final é o limiar global, com a auditoria de cobertura como monitoramento permanente por campus, modo, operação, escolaridade e faixa salarial — concentração acompanhada, nunca escondida, e sem promessa de equidade demográfica onde a base não tem atributos protegidos.

Score alto, então, significa apoio mais próximo: check-ins nos dias 7, 30 e 60 para a faixa alta, no dia 30 para a média, nenhum da fila para a baixa. Nunca significa veto, nunca significa porta fechada, nunca entra em decisão de contratação. A pessoa pontuada não é um risco a ser evitado; é alguém cuja entrada merece mais cuidado.

E porque apoiar custa tempo de gente, o desenho inclui um grupo de controle de 20% das admissões, sorteado dentro de cada estrato de faixa × campus × modo, sem exibição do score e sem os check-ins da fila, para que o efeito das ações possa ser medido em vez de presumido. Aqui a honestidade precisa ser completa: o controle está desenhado, o efeito ainda não foi medido. O modelo não reduziu turnover neste projeto; ele foi desenhado para que a redução, se vier, possa ser provada.

Sucesso também não é AUC. No cenário central de custos, declarado como cenário e não como realizado, a operação custa o equivalente a um ponto de equilíbrio de 1,20 caso de turnover evitado por 100 admissões — uma redução relativa de 23,9% nos casos da faixa alta exibida. Nenhum retorno realizado é alegado. E há um limite que o próprio desenho expõe: o efeito mínimo que o controle atual conseguiria detectar é maior que a redução que pagaria a operação. Ou seja, do jeito que está, o experimento não enxerga o efeito que o justificaria; em uso real, seria preciso ampliar safra ou tempo de leitura antes de prometer retorno. Declarar essa fronteira é parte do rigor — e é também o que separa este trabalho de marketing vazio. O critério de parar é pré-registrado: fila sem ganho sobre as alternativas, calibração degradada, carga acima da capacidade ou efeito abaixo do ponto de equilíbrio implicam revisão ou encerramento. Score não vira ritual.

> **Evidência —** Na mesma capacidade, score captura 11,24 casos por 100 e a regra simples, 11,33: empate prático declarado, ambos acima da aleatória esperada (9,65). Equalizar cobertura por recorte custaria 0,97 caso por 100. Controle de 20% estratificado desenhado; efeito não medido; break-even central de 1,20 caso evitado por 100, só em cenários.

Se o leitor ler um ato só, que seja este. Não porque o modelo seja o mais sofisticado do projeto — ele é, deliberadamente, simples. Mas porque é aqui que técnica e julgamento se encontram sem disfarce: um sinal modesto, declarado modesto e conferido contra o teto do sinal; uma regra de uso auditada e precificada antes de machucar alguém; um empate dito em voz alta; e uma promessa que não foi feita, porque ainda não pode ser cumprida. É assim que se age sobre risco sem transformar risco em sentença.

> **Porta aberta —** Se um modelo apontasse quem tem maior propensão a sair na sua operação, o que aconteceria com essas pessoas no dia seguinte — apoio ou barreira? Para aprofundar: a leitura executiva, o model card, o pipeline testado e as apresentações da fase 4 estão no repositório, na pasta da fase.
---

## Ato V — Crescer

*Fase 5 — expansão. A pergunta: onde expandir sem deixar o tamanho decidir sozinho?*

Expandir é a decisão mais cara e menos reversível de uma operação de pessoas. Abrir uma unidade nova compromete anos de contratação, gestão e custo fixo. E é também a decisão mais tentada pelo atalho: escolher a maior cidade, chamar isso de estratégia e encerrar a discussão. A quarta recusa do projeto é não coroar a maior cidade.

Antes de qualquer cálculo, três princípios foram declarados. Primeiro: escala mínima é filtro, não mérito — uma cidade precisa ter tamanho suficiente para sustentar a operação, mas passar do piso não é virtude adicional. Segundo: escala entra uma única vez no modelo; se a população aparece em várias variáveis ao mesmo tempo, o tamanho decide sozinho disfarçado de análise. Terceiro: atributos se comparam como densidade, não como contagem bruta, porque contagem bruta é só tamanho com outro nome.

Desses princípios decorre o desenho. O piso é de 400 mil habitantes. Vinte cidades candidatas, estratificadas por região, entram na comparação. A população é real, do IBGE 2025; as demais variáveis são sintéticas e rotuladas como tal — quem lê sabe exatamente onde termina o dado público e onde começa a simulação. Os pesos dos atributos são declarados, de 1 a 8, escolhidos antes do cálculo e expostos para discussão, não estimados a partir de um resultado desejado. A população entra em logaritmo, com peso 3 de um total de 79 — 3,8% da decisão. As contagens viram taxa por 100 mil habitantes. O tamanho conta. Conta uma vez, no lugar dele.

Na primeira rodada, com as 20 candidatas, o topo é Rio de Janeiro, com 63,8 pontos, seguido de Florianópolis, com 56,4, e Maceió, com 54,4. A quarta colocada está a apenas 0,5 ponto da terceira, e as margens entre as candidatas do bloco da frente ficam entre 0,5 e 0,9 ponto. Margem pequena é informação, não defeito: ela diz que o modelo, com a incerteza das variáveis que tem, não distingue essas cidades com a precisão que um veredito exigiria. Margem pequena recomenda lista curta, não coroação.

Um teste simples confirma que o desenho fez o que prometeu. A correlação de Spearman entre a posição no ranking e a população é de −0,31: tamanho influencia a posição, sem decidir sozinho. Se o ranking fosse só população disfarçada, essa correlação contaria outra história.

> **Evidência —** Nas 20 candidatas: Rio de Janeiro 63,8, Florianópolis 56,4, Maceió 54,4, com margens de 0,5 a 0,9 ponto no bloco da frente. Spearman de −0,31 entre posição e população: o tamanho influencia, sem decidir sozinho.

Então entra a diretoria — e entra do jeito certo: declarando. Rio de Janeiro, Brasília e Porto Alegre foram excluídas por decisão qualitativa registrada, antes do recálculo, com os motivos escritos. Isso mantém auditável a fronteira entre o que o modelo mede e o que a diretoria decide. Modelo não decide sozinho; diretoria não decide escondida atrás do modelo. Cada um assina a sua parte.

Recalculado o score nas 17 candidatas restantes, Florianópolis marca 57,6 e Maceió, 57,1: um par de liderança, não um vencedor. Da terceira à sexta posição, o bloco se separa por 0,5 a 1,4 ponto — equivalentes, para todos os efeitos práticos. A análise de sensibilidade leave-one-out, que retira um atributo de cada vez e observa quem permanece no topo, confirma quem é robusto e quem é décimo de score. Quem só lidera com todos os atributos presentes lidera por acidente de desenho.

A recomendação final é um pool de cinco visitas presenciais — Florianópolis, Maceió, Goiânia, Campo Grande e Teresina — em vez de três. O raciocínio é de custo e de lógica. Duas visitas a mais custam pouco diante de instalar e operar uma unidade por anos. E a etapa qualitativa, a visita, só consegue discriminar o que o modelo declarou equivalente se receber equivalentes: mandar três cidades para o campo quando seis estão empatadas dentro da margem é deixar o corte arbitrário decidir pela visita. O roteiro presencial aplica a mesma régua nas cinco: evidência antes de impressão, os mesmos itens observados, na mesma ordem, para que a comparação de campo seja comparação, e não turismo com relatório.

Um comparativo amarra este ato aos anteriores. As cinco primeiras candidatas pontuam acima da melhor cidade atual quando medidas na mesma régua: Belo Horizonte, a melhor das atuais, marca 51,9; Natal, 46,4. Crescer, aqui, não é trocar de praça nem fugir do campus frágil. É ganhar atratividade em relação ao que já se tem — e saber disso com número, antes de assinar qualquer contrato.

> **Porta aberta —** Na última decisão de expansão que você viu, o tamanho da cidade contou uma vez — ou contou em todas as variáveis ao mesmo tempo? Para aprofundar: a leitura da fase 5, a metodologia do score, o documento de decisão e o roteiro de visita presencial estão no repositório.

---

## Ato VI — Governar

*Fase 6 — metas e bônus. A pergunta: como pagar pelo resultado sem regra criada depois?*

No fim do ano, todo sistema de metas vira uma pergunta simples e perigosa: quanto cada um recebe, e quem decide a regra? Se a regra nasce depois do resultado, ela não é regra. É negociação — e negociação sobre bônus, depois que todos já sabem quanto alcançaram, corrói a confiança no sistema inteiro, mesmo quando cada ajuste individual parece razoável. A quinta recusa do projeto é não escrever a regra do bônus depois do resultado.

Governar, neste ato, começa pela estrutura. A hierarquia tem 187 unidades. A cascata reúne 843 metas: 503 quantitativas, vindas de sistema fonte, e 340 qualitativas, com evidência registrada — porque meta qualitativa sem evidência vira opinião com peso no pagamento. O template de preenchimento é compartilhável e mostra a origem de cada campo por cor: o que veio do sistema, o que é preenchimento manual, o que é cálculo. A importação interrompe diante de erro em vez de consolidar em silêncio; erro de importação descoberto no fechamento é erro que já virou pagamento. E o acesso é travado por subárvore hierárquica: cada gestor enxerga a própria unidade e as subordinadas, nada além. Dado de remuneração não é dado de curiosidade.

O fechamento do ciclo mostra por que a regra precisa existir antes. O alcance da empresa é de 100,3%. Se o pagamento fosse a média dos alcances, a história terminaria aí, com bônus cheio e teto ignorado. Mas o fator final médio é de 0,919. Entre o alcance e o pagamento moram as travas declaradas: alcance acima do teto não paga sem limite, meta abaixo do piso não é compensada pelo brilho das outras, e nenhuma redução aparece sem causa nomeada. São 84 unidades elegíveis ao bônus. Oito tiveram trava aplicada, cada uma com a causa registrada. O bônus calculado é de R$ 3.210.019,63, sobre um alvo de R$ 3.472.188,60.

> **Evidência —** Alcance da empresa de 100,3%, fator final médio de 0,919. Oito unidades com trava aplicada e causa nomeada. Bônus de R$ 3.210.019,63 sobre alvo de R$ 3.472.188,60. Paga-se desempenho dentro de regra declarada, não a média dos alcances.

Essa é a frase do ato: paga-se desempenho dentro de regra declarada, não a média dos alcances. Alcance, pagamento e governança são três coisas distintas, e confundi-las é a origem de quase toda disputa de bônus. Quem alcançou acima do teto sabe por que não recebeu acima dele: a regra estava escrita antes. Quem teve trava sabe qual meta a causou: a causa está nomeada. O sistema pode ser contestado — e deve poder ser —, mas contesta-se a regra, em aberto, para o próximo ciclo. Não se renegocia o passado.

Há uma coerência final que fecha o arco dos seis atos. Turnover até 90 dias, absenteísmo e clima — os fenômenos ouvidos no Ato I e medidos no Ato II — viraram metas do catálogo governado aqui. E a ordenação dos campi no fechamento é a mesma que coortes e scoring já haviam mostrado: Belo Horizonte com 101,6%, São Paulo com 101,5%, Curitiba com 100,5% e Natal com 97,3%. A empresa governada é a mesma que foi ouvida, medida e acompanhada. Nenhuma fase criou uma empresa nova para caber na técnica da vez. É um sistema só, olhado por seis perguntas.

> **Porta aberta —** No último fechamento de bônus que você viu, cada redução tinha causa nomeada — ou a regra foi sendo escrita enquanto os números apareciam? Para aprofundar: a leitura da fase 6, o painel de metas com acesso por hierarquia, o template de preenchimento e o motor de cálculo estão no repositório.

---

## Epílogo — O que fica

O que fica, quando os números acabam, são as recusas. Elas são o resumo mais honesto deste projeto, porque técnica se aprende em curso; recusa se aprende operando.

- **Não ouvir só quem respondeu.** A ausência também é dado, e a média sem correção fala mais alto por quem já tinha voz.
- **Não comparar safra sem janela.** Quem ainda não teve tempo de sair não reteve melhor; só foi observado menos.
- **Não vetar pelo score.** Risco apontado pelo modelo recebe acompanhamento, nunca porta fechada — e a regra de uso é auditada como o modelo.
- **Não coroar a maior cidade.** Tamanho é filtro e um atributo entre outros; margem pequena pede lista curta e visita, não veredito.
- **Não escrever a regra do bônus depois do resultado.** Regra declarada antes, trava com causa nomeada, pagamento que se explica linha a linha.

As limitações, declaradas em bloco e na mesma voz das conquistas: os dados são sintéticos, com efeitos plantados e depois recuperados pelas análises — o que prova que o método encontra o que foi plantado, não que os efeitos existam nessa magnitude em qualquer empresa real. Os parâmetros de desenho, como os pesos do score de expansão, foram declarados, não estimados. O grupo de controle do scoring está desenhado para medir o efeito do acompanhamento, mas esse efeito ainda não foi estimado; nenhum ato deste documento afirma que o turnover caiu. O login do painel de metas é simulado. O que o projeto prova é método e julgamento sobre uma empresa fictícia. O que ele não prova está dito com a mesma clareza, porque quem declara o limite do próprio trabalho merece mais confiança, não menos.

Para quem quiser continuar a leitura, há três caminhos, por tempo disponível. **Três minutos:** o mapa das sete fases no README do repositório, com o fio e os números de abertura. **Vinte minutos:** este documento inteiro, do prólogo ao epílogo. **Uma tarde:** as leituras de cada fase, na ordem dos atos, com os scripts e painéis abertos ao lado — cada número desta história refeito a partir da fonte. Quem trabalha com pessoas pode começar pelo Ato IV. Quem decide expansão, pelo Ato V. Quem fecha bônus, pelo Ato VI. A história foi escrita para ser lida em ordem, mas cada ato sustenta a própria pergunta.

Durante 17 anos, esse sistema existiu dentro de uma empresa, com dados reais e decisões reais. Aqui, ele foi reconstruído em aberto, com dados sintéticos declarados, para que o modo de trabalhar pudesse ser examinado sem expor ninguém. As ferramentas mudaram. As perguntas, não: quem não respondeu, onde a saída mora, o que acontece com quem o modelo aponta, onde crescer sem deixar o tamanho decidir, como pagar sem regra criada depois.

Os números mudam a cada empresa. O cuidado com eles, não.
