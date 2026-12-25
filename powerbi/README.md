# Fase 3 — Painel Power BI (listening × coortes)

![Visão executiva](capturas/pagina-1-visao-executiva.png)

**Achado:** nos primeiros 90 dias, a saída concentra-se onde a
experiência de entrada é mais frágil — presencial (28,6%),
Natal (28,2%) e faixa salarial até R$ 1.900 (30,2%) — e a
escuta aponta na mesma direção por campus, sem que isso prove
causalidade. Saída geral de 24,7% sobre 7.357 admissões com
janela completa de 90 dias; listening com 6.000 respondentes e
60,2% de favorável em bem-estar.

## Como abrir (2 minutos)

```text
1. Abrir fase-3-painel.pbip no Power BI Desktop.
2. Conferir sem filtro: 8.000 admissões, 7.357 base 90 dias,
   24,7% saída, 75,3% retenção, 6.000 respondentes.
3. Navegar: Visão executiva, Coortes e retenção, Listening ×
   coortes, Operação e composição, Método e limites.
4. Filtrar por Campus e Modo de trabalho na lateral.
```

Dados sintéticos do people-analytics-lab. Modelo estrela:
`fato_admissoes` (8.000), `fato_respondentes` (6.000),
`dim_campus`, `dim_modo_trabalho`, `dim_operacao`.

## Definições que sustentam cada número

- Base 90 dias: 7.357 de 8.000 admissões com janela completa
  observável; 643 fora por censura (8,0%), nunca contados como
  retidos.
- Saída e retenção no mesmo horizonte de 90 dias; retenção é o
  complemento da saída. Curvas de Kaplan-Meier ficam no desenho
  Streamlit.
- Diferenças entre taxas em pontos percentuais (p.p.).
- Total é soma de contagens, nunca média de percentuais:
  favorável geral ponderado 60,2%.
- Listening entre respondentes, sem taxa de resposta calculável;
  margem maior onde a base é menor (Belo Horizonte 3,2 p.p. com
  842 respondentes; Natal 2,1 p.p. com 2.126).
- Dispersão favorável × saída tem 4 campi: leitura de padrão,
  não prova estatística, sem correlação.
- Célula com base menor que 30 não se ranqueia.

## Conferência

| Número | Valor sem filtro |
|---|---|
| Admissões / base 90 dias | 8.000 / 7.357 |
| Saída até 90 dias / retenção | 24,7% / 75,3% |
| Saída por modo | Presencial 28,6% · Híbrido 21,1% · Remoto 19,9% |
| Saída por campus | Natal 28,2% · Curitiba 23,4% · São Paulo 22,8% · Belo Horizonte 22,2% |
| Saída por faixa salarial | Até R$ 1.900: 30,2% · R$ 1.901–2.500: 23,1% · Acima de R$ 2.500: 22,7% |
| Saída por operação | Vendas 25,5% · Atendimento 24,8% · Suporte técnico 24,4% · Backoffice 24,1% |
| Respondentes / favorável | 6.000 / 60,2% (BH 65,2% · Natal 58,0%) |

Medidas novas da versão estendida, com validação esperada, em
[`medidas-estendida.dax`](medidas-estendida.dax). Capturas das
cinco páginas em [`capturas/`](capturas/).

