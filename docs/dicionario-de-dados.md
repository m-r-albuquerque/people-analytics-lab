# Dicionário de dados

Dicionário único e compartilhado entre as fases: mesma empresa fictícia,
mesmos campi, operações e modos de trabalho. Cobre as fases 1 a 6.

## Convenções de dimensão (todas as fases)

| Dimensão | Valores padronizados |
|---|---|
| campus | Natal, São Paulo, Curitiba, Belo Horizonte |
| operacao | Atendimento, Vendas, Suporte técnico, Backoffice |
| modo_trabalho | Presencial, Híbrido, Remoto (capitalizado) |

Padronizações aplicadas entre fases, declaradas aqui para a dimensão
conformada não quebrar em dois valores para o mesmo conceito:

- **Operação:** grafada "Back office" na base da fase 1 e "Backoffice"
  da fase 2 em diante. A grafia padronizada do projeto é **Backoffice**;
  ao conformar dimensões, "Back office" deve ser normalizado para
  "Backoffice" antes da união.
- **Modo de trabalho:** minúsculo na base da fase 1 ("presencial",
  "remoto", "híbrido") e capitalizado da fase 2 em diante
  ("Presencial", "Remoto", "Híbrido"). A forma padronizada é a
  capitalizada; o mart da fase 3 normaliza com `INITCAP`.

## Fase 1 — dados/respondentes.csv; raw/staging/mart no PostgreSQL

Base sintética gerada por `python/gerar_base_sintetica.py` (seed 42):
6.000 respondentes. Pipeline em camadas: `raw.respondentes` (dado como
chegou), `staging.respondentes` (limpo e tipado) e marts analíticos.

| Campo | Tipo | Descrição |
|---|---|---|
| id_respondente | texto | Identificador sintético do respondente |
| campus | texto | Campus do respondente |
| operacao | texto | Operação; nesta base, "Back office" (ver padronização acima) |
| modo_trabalho | texto | Nesta base, minúsculo: presencial, remoto ou híbrido |
| tempo_casa_meses | inteiro | Tempo de casa em meses |
| nota_lideranca | inteiro 1–5 | Bloco liderança |
| nota_reconhecimento | inteiro 1–5 | Bloco reconhecimento |
| nota_desenvolvimento | inteiro 1–5 | Bloco desenvolvimento |
| nota_bem_estar | inteiro 1–5 | Bloco bem-estar |
| nota_pertencimento | inteiro 1–5 | Bloco pertencimento |

### mart.por_campus
Respondentes, médias, percentual favorável (notas 4 e 5) e margem de
erro em pontos percentuais com IC 95%, por campus.

### Regras da fase 1
- Percentual favorável: parcela de notas 4 e 5 no bloco declarado;
  o indicador de manchete da fase é o favorável de bem-estar.
- Supressão: recorte com menos de 30 respondentes não exibe resultado.
- Raking: pesos ajustados por campus e modo de trabalho até reproduzir
  a composição-alvo declarada da população fictícia (campi com 25%
  cada; presencial 50%, remoto 30%, híbrido 20%). O alvo é premissa de
  desenho, não população observada: a base reúne só respondentes, sem
  população convidada, e portanto sem taxa de resposta calculável.
- Efeitos plantados no gerador, para a análise ter o que encontrar:
  bônus na média latente dos cinco blocos para remoto e para Belo
  Horizonte; respondentes gerados com composição de campus e modo
  diferente da composição-alvo, para a ponderação ter o que corrigir.

## Fase 2 — dados/admissoes.csv

Base sintética gerada por `python/gerar_admissoes_sinteticas.py`
(seed 42): 8.000 admissões entre 01/01/2023 e 31/12/2025, analisadas
por `python/analise_coortes.py`.

| Campo | Tipo | Descrição |
|---|---|---|
| id_funcionario | inteiro | Identificador sintético da admissão (1–8.000) |
| data_admissao | data | Data de admissão, dentro da janela 2023–2025 |
| data_desligamento | data ou vazio | Data de saída; vazio = sem desligamento até 31/12/2025 (censurado à direita) |
| campus | texto | Campus da admissão |
| operacao | texto | Operação, grafia padronizada ("Backoffice") |
| modo_trabalho | texto | Presencial, Híbrido ou Remoto |
| escolaridade | texto | Ensino médio, Superior incompleto ou Superior completo |
| salario_entrada | decimal (R$) | Salário de entrada, piso de R$ 1.500 |

### Campos derivados na análise
| Campo | Descrição |
|---|---|
| saiu | Verdadeiro quando há data de desligamento na janela |
| tempo_observado | Dias da admissão até a saída, ou até 31/12/2025 para quem ficou |
| safra | Mês de admissão (AAAA-MM), a coorte da análise |
| faixa_salario | Até R$ 1.900 ou acima de R$ 1.900 |

### Regras da fase 2
- Censura à direita: para cada horizonte (30, 60, 90, 180 dias), só
  entram admissões com janela completa de observação até aquele
  horizonte — senão as safras recentes pareceriam reter mais só por
  não terem tido tempo de sair. No horizonte de 90 dias, são 7.357 das
  8.000 admissões.
- Sobrevivência por Kaplan-Meier, com quem não saiu entrando como
  censurado no tempo observado, sobre as 8.000 admissões — denominador
  distinto do da taxa de janela completa.
- Diferenças entre grupos reportadas em pontos percentuais, com
  IC 95% e valor-p.
- Efeitos plantados no gerador: saída precoce maior no presencial, em
  Natal e com salário de entrada abaixo de R$ 1.900; menor com
  superior completo.

## Fase 3 — modelo estrela (sql/05_mart_estrela.sql; powerbi/medidas.dax)

Duas tabelas fato e dimensões conformadas sobre as bases das fases 1
e 2. O painel entregue é Streamlit sobre os CSVs, reaplicando as
regras do mart; as medidas DAX ficam versionadas em
`powerbi/medidas.dax`.

### mart.fato_admissoes (1 linha por admissão, 8.000)
Campos da fase 2, com modo normalizado por `INITCAP`, mais:

| Campo | Descrição |
|---|---|
| faixa_salarial | Até R$ 1.900; R$ 1.901–2.500; Acima de R$ 2.500 |
| dias_ate_saida | Dias da admissão até o desligamento; vazio para quem não saiu |
| janela_completa_30/60/90/180 | Verdadeiro quando a admissão teve o horizonte completo de observação até 31/12/2025 — a censura da fase 2 como regra do modelo |

### mart.fato_respondentes (1 linha por respondente, 6.000)
Campos da fase 1, com modo normalizado por `INITCAP`.

### Dimensões conformadas
`dim_campus`, `dim_modo_trabalho` e `dim_operacao`: valores únicos das
duas fatos, após as padronizações de operação e modo declaradas nas
convenções acima. Sem a normalização de "Back office" para
"Backoffice", `dim_operacao` nasceria com cinco valores para quatro
operações.

### Regras da fase 3
- Medidas de saída filtram pela flag de janela completa do horizonte;
  nenhum visual mostra safra recente "retendo mais" por falta de tempo
  de observação.
- Saída até 90 dias conta somente admissões com `dias_ate_saida`
  preenchido e até 90; quem não saiu não entra no numerador.
- O painel reproduz os números da leitura da fase 2; painel que não
  reproduz a análise é decoração.

## Fase 4 — dados/base_modelagem.csv; dados/lista_operacional_simulada.csv

### base_modelagem.csv
Admissões com janela completa de 90 dias (7.357 linhas), extraídas da
base da fase 2 por `python/base_modelagem.py`. Só variáveis conhecidas
na admissão entram como preditoras.

| Campo | Descrição |
|---|---|
| id_funcionario, data_admissao | Identificador e data da admissão |
| campus, operacao, modo_trabalho, escolaridade, salario_entrada | Variáveis de admissão (preditoras) |
| saiu_90 | Alvo: 1 se houve desligamento até 90 dias, 0 caso contrário |

### lista_operacional_simulada.csv
Simulação de implantação sobre a safra de 2025 (2.056 linhas), gerada
por `python/simulacao_implementacao.py`.

| Campo | Descrição |
|---|---|
| id_funcionario, data_admissao, campus, modo_trabalho | Identificação e recorte da admissão |
| prob | Probabilidade prevista de saída até 90 dias pelo modelo |
| faixa | Faixa de risco dentro do recorte campus × modo: alta (topo de 20%), média (20–50%) ou baixa |
| grupo | `acompanhamento` (score exibido, acompanhamento acionado) ou `controle` (20% sem exibição do score) |
| acoes | Ações de acompanhamento previstas para a faixa e o grupo |

### Regras da fase 4
- Validação por corte temporal: treino anterior a 2025, teste de 2025
  em diante.
- Sinalização dentro de cada recorte campus × modo, nunca por limiar
  global único; score alto vira acompanhamento, nunca veto.
- Limiar e faixas são quantis da própria safra avaliada (leitura
  retrospectiva); em operação, viriam da safra anterior fechada.

## Fase 5 — dados/candidatas.csv

20 cidades candidatas com ao menos 400 mil habitantes, fora dos campi
atuais, geradas por `python/gerar_candidatas.py` (seed 42). População
real de fonte pública (IBGE, estimativas com referência em
01/07/2025); demais variáveis sintéticas, rotuladas pelo sufixo
`_sintetico`, sem afirmar fato sobre cidade real.

| Campo | Descrição |
|---|---|
| cidade, uf, regiao | Identificação da candidata |
| populacao | População real (IBGE) |
| fonte_populacao, ano_referencia_populacao | Fonte e ano de referência da população |
| faixa_18_35_pct_sintetico | Parcela de 18 a 35 anos (sintética) |
| escolaridade_media_anos_sintetico | Escolaridade média em anos (sintética) |
| universidades_sintetico | Contagem de universidades (sintética) |
| nivel_ingles_pct_sintetico | Nível de inglês (sintético) |
| concorrencia_empresas_sintetico | Empresas concorrentes por mão de obra (sintético) |
| imoveis_disponiveis_sintetico, preco_m2_sintetico | Oferta e preço de imóveis (sintéticos) |
| criminalidade_taxa_100k_sintetico | Criminalidade por 100 mil habitantes (sintética) |
| grandes_empresas_sintetico | Grandes empresas instaladas (sintético) |
| incentivos_fiscais_indice_sintetico, estabilidade_institucional_indice_sintetico | Índices de incentivos e estabilidade institucional (sintéticos) |
| processos_trabalhistas_taxa_sintetico, forca_sindical_indice_sintetico | Processos trabalhistas e força sindical (sintéticos) |
| voos_semanais_sintetico, horas_voo_sao_paulo_sintetico | Conectividade aérea (sintética) |
| natureza_variaveis | Declaração da natureza real/sintética das variáveis da linha |

### Regras da fase 5
- Escala mínima é filtro (400 mil habitantes), não critério de
  ranking; população entra uma única vez no score, em log, com peso 3.
- Atributos de contagem são comparados como densidade (taxa por
  100 mil habitantes), para o tamanho não decidir sozinho.
- Pesos declarados de 1 a 8 por variável, com direção maior/melhor ou
  menor/melhor; sensibilidade leave-one-out obrigatória.
- A etapa quantitativa ordena candidatas; exclusões qualitativas e o
  pool final de visitas são decisão registrada em
  `docs/fase-5-diretoria.md` e `docs/fase-5-leitura.md`.

## Fase 6 — estrutura, metas e fechamento

Bases sintéticas geradas e consolidadas pelos scripts da fase 6
(`python/gerar_estrutura_metas.py`, `python/gerar_template.py`,
`python/importar_template.py`, `python/motor_metas_bonus.py`). Valores
monetários e de salário carregam o sufixo `_sintetico`; campos
`dado_sintetico` declaram a natureza sintética da linha.

### dados/estrutura.csv (187 unidades)
| Campo | Descrição |
|---|---|
| unidade_id, unidade, nivel | Identificação, nome e nível hierárquico da unidade |
| unidade_pai_id | Unidade superior na hierarquia (vazio no topo) |
| diretoria, area, campus | Recortes organizacionais da unidade |
| papel_gestor, titular_codigo | Papel do gestor e código do titular (sem nome de pessoa) |
| headcount | Pessoas na unidade |
| modo_predominante | Modo de trabalho predominante da unidade |
| salario_mensal_sintetico, bonus_alvo_pct | Base salarial sintética e percentual de bônus-alvo |

### dados/metas.csv (843 metas: 503 quantitativas, 340 qualitativas)
| Campo | Descrição |
|---|---|
| unidade_id, meta_id, meta_nome | Unidade, identificação e nome da meta |
| tipo | Quantitativa ou qualitativa |
| fonte | Origem da meta (sistema fonte ou avaliação qualitativa) |
| unidade_medida, direcao | Unidade de medida e direção (maior/melhor ou menor/melhor) |
| peso_pct | Peso da meta no score da unidade; quantitativas somam 80%, qualitativas 20% |
| meta, ano | Valor-alvo e ano de referência |

### Resultados e consolidação
| Arquivo | Conteúdo |
|---|---|
| dados/resultados_automatizados.csv | Resultado por unidade/meta vindo de sistema fonte (`sistema_fonte`, `extraido_em`) |
| dados/avaliacoes_qualitativas_sinteticas.csv | Nota qualitativa de 1 a 5 com `evidencia`, `avaliador_papel` e `data_avaliacao` |
| dados/metas_consolidadas.csv | Metas com resultado, nota, evidência, `origem_resultado` e `status_revisao` |
| dados/metas_com_alcance.csv | Consolidada mais `alcance_pct`, `alcance_teto_pct` (teto de leitura em 130%) e `fator_meta` |
| dados/relatorio_importacao.md | Relatório da importação do template preenchido |
| dados/resumo_fechamento.md | Resumo do fechamento do ciclo |

### dados/fechamento_bonus.csv (por unidade)
| Campo | Descrição |
|---|---|
| unidade_id, unidade, nivel, diretoria, area, campus | Identificação e recortes da unidade |
| papel_gestor, titular_codigo, headcount | Gestão e tamanho da unidade |
| alcance_ponderado_pct | Alcance ponderado das metas quantitativas |
| media_qualitativa | Média das notas qualitativas (1 a 5) |
| fator_bruto, fator_final | Fator de pagamento antes e depois das travas de governança |
| travas_aplicadas | Travas que atuaram na unidade (corporativa, qualidade, qualitativa) |
| bonus_alvo_sintetico, bonus_calculado_sintetico | Bônus-alvo e bônus calculado da unidade (sintéticos) |
| status | Situação da unidade no fechamento (elegível ou não) |

### Regras da fase 6
- Nota qualitativa de 1 a 5 convertida em alcance pela tabela 40%,
  70%, 90%, 105% e 120%; item qualitativo exige evidência, papel
  avaliador e data.
- Fator de pagamento por meta: abaixo de 80% de alcance, zero; de 80%
  a 100%, interpolação de 0,40 a 1,00; de 100% a 130%, de 1,00 a 1,30;
  acima de 130%, permanece 1,30.
- Três travas de governança atuam sobre o fator bruto, nesta ordem e
  registradas por unidade: corporativa, qualidade e qualitativa.
- Acesso ao painel por hierarquia: cada papel gestor enxerga somente a
  própria subárvore.
