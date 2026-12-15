# Dicionário de dados

Dicionário único e compartilhado entre as fases: mesma empresa fictícia, mesmos campi, operações e modos de trabalho.

## Fase 1 — raw.respondentes / staging.respondentes
| Campo | Tipo | Descrição |
|---|---|---|
| id_respondente | texto | Identificador sintético do respondente |
| campus | texto | Natal, São Paulo, Curitiba ou Belo Horizonte |
| operacao | texto | Atendimento, Suporte técnico, Vendas ou Back office |
| modo_trabalho | texto | presencial, remoto ou híbrido |
| tempo_casa_meses | inteiro | Tempo de casa em meses |
| nota_lideranca | inteiro 1–5 | Bloco liderança |
| nota_reconhecimento | inteiro 1–5 | Bloco reconhecimento |
| nota_desenvolvimento | inteiro 1–5 | Bloco desenvolvimento |
| nota_bem_estar | inteiro 1–5 | Bloco bem-estar |
| nota_pertencimento | inteiro 1–5 | Bloco pertencimento |

### mart.por_campus
Respondentes, médias, percentual favorável (notas 4 e 5) e margem de erro em pontos percentuais com IC 95%.

### Regras da fase 1
- Supressão: recorte com menos de 30 respondentes não exibe resultado.
- Raking: pesos ajustados por campus e modo de trabalho até reproduzir a composição-alvo da população.

## Fase 2 — dados/admissoes.csv
Base sintética gerada por `python/gerar_admissoes_sinteticas.py` (seed 42): 8.000 admissões entre 01/01/2023 e 31/12/2025, analisadas por `python/analise_coortes.py`.

| Campo | Tipo | Descrição |
|---|---|---|
| id_funcionario | inteiro | Identificador sintético da admissão (1–8.000) |
| data_admissao | data | Data de admissão, dentro da janela 2023–2025 |
| data_desligamento | data ou vazio | Data de saída; vazio = sem desligamento até 31/12/2025 (censurado à direita) |
| campus | texto | Natal, São Paulo, Curitiba ou Belo Horizonte |
| operacao | texto | Atendimento, Vendas, Suporte técnico ou Backoffice |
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
- Censura à direita: para cada horizonte (30, 60, 90, 180 dias), só entram admissões com janela completa de observação até aquele horizonte — senão as safras recentes pareceriam reter mais só por não terem tido tempo de sair.
- Sobrevivência por Kaplan-Meier, com quem não saiu entrando como censurado no tempo observado.
- Diferenças entre grupos reportadas em pontos percentuais, com IC 95% e valor-p.
- Efeitos plantados no gerador, para a análise ter o que encontrar: saída precoce maior no presencial, em Natal e com salário de entrada abaixo de R$ 1.900; menor com superior completo.
