# Dicionário de dados — fase 1

## raw.respondentes / staging.respondentes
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

## mart.por_campus
Respondentes, médias, percentual favorável (notas 4 e 5) e margem de erro em pontos percentuais com IC 95%.

## Regras
- Supressão: recorte com menos de 30 respondentes não exibe resultado.
- Raking: pesos ajustados por campus e modo de trabalho até reproduzir a composição-alvo da população.
