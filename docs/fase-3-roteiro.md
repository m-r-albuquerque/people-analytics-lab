# Fase 3 — Power BI/DAX em modelo estrela

> **Registro de desenho, superado na camada de apresentação.** Documento de processo da fase 3; a entrega vigente — painel em Streamlit sobre os CSVs, reaplicando as regras do mart, com medidas DAX versionadas — está descrita em `docs/fase-3-leitura.md`. Passos referentes a arquivo .pbix e exportação de páginas não correspondem à entrega final.

## Objetivo
Transformar o diagnóstico das fases 1 e 2 em painel executivo: o listening
(fase 1) e as coortes (fase 2) da mesma empresa fictícia, no mesmo modelo,
com as medidas em DAX versionadas no repositório — não escondidas dentro do
arquivo .pbix.

## Decisões de desenho
1. **Duas tabelas fato, dimensões conformadas.** `fato_admissoes` (1 linha por
   admissão, 8.000) e `fato_respondentes` (1 linha por respondente da fase 1)
   compartilham `dim_campus`, `dim_modo_trabalho`, `dim_operacao` e
   `dim_calendario`. É isso que permite cruzar experiência e comportamento
   pelos mesmos cortes.
2. **Censura dentro da medida, não no visual.** As flags
   `janela_completa_30/60/90/180` nascem no mart SQL e as medidas de saída
   filtram por elas com CALCULATE. Assim nenhum gráfico mostra safra recente
   "retendo mais" só por não ter tido tempo de sair — o cuidado da fase 2
   vira regra do modelo.
3. **Normalização antes do modelo.** Na fase 1 o modo veio minúsculo
   ("presencial"), na fase 2 capitalizado ("Presencial"). O mart padroniza
   com INITCAP; sem isso a dimensão conformada quebra em dois valores.
4. **DAX versionado.** Todas as medidas ficam em `powerbi/medidas.dax` no
   Git; o .pbix entra como binário de referência e as páginas são exportadas
   em imagem/PDF para o portfólio.

## Passos
2. Rodar `sql/05_mart_estrela.sql`: fato de admissões com flags de janela e
   dias até a saída, fato de respondentes normalizado e dimensões.
3. Importar os marts no Power BI (PostgreSQL local ou CSV exportado) e montar
   o modelo estrela: relacionamentos 1:N das dimensões para as duas fatos,
   direção única.
4. Criar as medidas de `powerbi/medidas.dax`: admissões, saída até 90 dias
   (n e %), retenção 90, diferença vs. geral em pp, respondentes, % favorável
   e margem de erro.
5. Página 1 — Coortes: cartões (retenção 90, saída presencial × remoto),
   barras de saída até 90 por campus, modo e faixa salarial, linha de
   retenção por safra mensal.
6. Página 2 — Listening × comportamento: % favorável por campus ao lado da
   saída até 90 do mesmo campus, com margem de erro visível.
7. Conferência: os números do painel têm de bater com a leitura da fase 2 —
   presencial 28,6%, remoto 19,9%, Natal 28,2%, São Paulo 22,8%, salário até
   R$ 1.900 com 30,2%, retenção geral de 75,3% em 90 dias.
8. Leitura executiva curta (`docs/fase-3-leitura.md`), dicionário de dados e
   README atualizados; exportar as páginas em imagem para `powerbi/`.

## Sinergia
O painel é onde as fases 1 e 2 se encontram: a página 2 coloca, campus a
campus, o que o listening dizia da experiência ao lado do que as coortes
mostraram do comportamento. As medidas e dimensões daqui são reaproveitadas
na fase 6 (metas/bônus) e contadas na fase 7.
