# people-analytics-lab

Reconstruo, com dados sintéticos e stack moderno, o sistema de
employee listening e workforce analytics que operei por 17 anos:
pesquisas de clima em escala, análise de desligamentos por safra,
scoring de risco, planejamento de contratação por localidade, metas
em cascata e fechamento de bônus.

A empresa é fictícia — quatro campi, operações e pessoas que não
existem — e os dados são sintéticos, gerados com efeitos plantados
para que cada análise possa ser conferida contra uma verdade
conhecida. Isso não é uma ressalva tímida no fim da página: é o pacto
de leitura. O que o projeto reconstrói é o modo de decidir; nenhum
número aqui afirma algo sobre uma empresa ou uma cidade real.

Portal profissional, com trajetória, cases e a história deste projeto em
versão web: [m-r-albuquerque.github.io](https://m-r-albuquerque.github.io)
· [História em 20 minutos](https://m-r-albuquerque.github.io/lab/historia/)

## English summary

I rebuild, with synthetic data and a modern stack, the employee
listening and workforce analytics system I operated for 17 years.
The company is fictional and every dataset is synthetic, generated
with planted effects so each analysis can be checked against a known
truth. What is not fictional is the way of working, and it runs
through all seven phases as a single thread: **listen before
concluding, measure without fooling yourself, act without punishing,
grow with criteria, pay by clear rules.**

Phase 1 listens: a SQL survey pipeline (raw → staging → mart) with
margins of error, raking to correct for who did not respond, and
small-cell suppression to protect anonymity. Phase 2 measures:
cohort analysis of 8,000 hires, restricted to complete observation windows (7,357 for the 90-day horizon), so
recent cohorts do not look better simply for not having had time to
leave. Phase 3 puts experience and behaviour in one star model and
dashboard that must reproduce the analysis numbers exactly — a panel
that does not reproduce the analysis is decoration. Phase 4 acts without vetoing: an explainable early-turnover score (temporal AUC 0.577, at the ceiling set by an oracle that knows the true planted risk) that triggers support, never rejection. Three disjoint cohorts separate training, threshold and operation, with a 90-day embargo; the global threshold is inherited from the previous cohort and coverage is audited as monitoring, not equalised by group — equalising would cost captured cases, and that price is stated. At the same operating capacity, the score queue captures 11.24 turnover cases per 100 hires against 11.33 for a declared simple rule: a practical tie, declared as such, with a 20% stratified control group designed to measure the effect of the actions. Phase 5 grows with
criteria: twenty candidate cities scored with declared weights,
population counted once, and a shortlist of five site visits instead
of an automatic winner when margins are smaller than the uncertainty.
Phase 6 pays by clear rules: 187 units, 843 cascaded goals, access
locked by hierarchy, and a bonus closing in which every reduction
has a named cause. Phase 7 tells the story: the consolidated
narrative that connects the six acts, their questions, their
evidence and their limits.

The numbers below are synthetic and labelled as such. The project
proves method and judgement on a fictional company; what it does not
prove is stated with the same clarity.

## O fio em uma tela

Seis atos, uma pergunta por ato — e a fase 7 contando a história
inteira. O caminho fácil existia em cada ato e foi recusado: ouvir só
quem respondeu, comparar safra sem janela completa, vetar pelo score,
coroar a maior cidade, ajustar a regra do bônus no fim do ciclo.

| Ato | A pergunta | Fase |
|---|---|---|
| I. Ouvir | O que as pessoas estão dizendo — e quem não respondeu? | 1 — Listening em SQL |
| II. Medir | Onde a saída precoce realmente se concentra? | 2 — Coortes em Python |
| III. Ver junto | Experiência e comportamento contam a mesma história? | 3 — Modelo estrela e painel |
| IV. Agir sem vetar | Como usar um modelo sem transformar risco em sentença? | 4 — Scoring com auditoria |
| V. Crescer | Onde expandir sem deixar o tamanho decidir sozinho? | 5 — Cidades candidatas |
| VI. Governar | Como pagar pelo resultado com regra declarada antes do cálculo? | 6 — Metas e bônus |
| Epílogo | O que fica quando os números acabam? | 7 — Storytelling consolidado |

**Ouvir antes de concluir. Medir sem se enganar. Agir sem punir.
Crescer com critério. Pagar com regra clara.**

## Quatro números, cada um com uma função

Todos sintéticos, todos conferíveis nos arquivos da fase de origem.
Número sem pergunta é ruído; número sem decisão é vaidade.

| Número (dados sintéticos) | O que ele mostra | Onde conferir |
|---|---|---|
| Saída até 90 dias de **24,7%** | A base honesta do scoring: só admissões com janela completa de observação (7.357 linhas) | [`fase-4/`](fase-4/) |
| Presencial **28,6%** × remoto **19,9%** | O maior divisor da saída precoce — a saída se concentra onde a experiência de entrada é mais frágil | Fases 2 e 3 |
| Alcance da empresa de **100,3%** | Alcance, pagamento e governança são coisas distintas: o fator final médio foi 0,919, com travas de causa nomeada | Fase 6 |
| Bônus de **R$ 3.210.019,63** sobre alvo de R$ 3.472.188,60 | O fechamento com regra declarada antes: paga-se desempenho dentro da regra, não a média dos alcances | Fase 6 |

## Caminhos de leitura, pelo tempo que você tem

**Três minutos — este mapa.** O fio, os atos e os quatro números
acima. É o suficiente para saber o que o projeto é e onde ele quer
chegar.

**Vinte minutos — a história.** O documento narrativo
[`docs/fase-7-historia.md`](docs/fase-7-historia.md) conta os seis
atos em texto corrido: a pergunta de cada fase, a evidência, a
decisão e o limite. É a porta de entrada recomendada para quem lê
sozinho, sem apresentação.

**Uma tarde — fase a fase.** Leituras, scripts e painéis, na ordem
dos atos:

1. **Ouvir** — [`docs/fase-1-roteiro.md`](docs/fase-1-roteiro.md),
   [`docs/dicionario-de-dados.md`](docs/dicionario-de-dados.md),
   [`docs/checklist-lgpd.md`](docs/checklist-lgpd.md),
   [`sql/`](sql/) e [`python/raking.py`](python/raking.py).
2. **Medir** — [`docs/fase-2-leitura.md`](docs/fase-2-leitura.md),
   [`docs/fase-2-roteiro.md`](docs/fase-2-roteiro.md) e
   [`python/gerar_admissoes_sinteticas.py`](python/gerar_admissoes_sinteticas.py).
3. **Ver junto** — [`docs/fase-3-leitura.md`](docs/fase-3-leitura.md), o painel em [`python/painel_coortes.py`](python/painel_coortes.py) e o painel Power BI em [`powerbi/README.md`](powerbi/README.md), com capturas das cinco páginas.
4. **Agir sem vetar** — [`fase-4/README.md`](fase-4/README.md), com [leitura executiva](fase-4/leitura-executiva.md), [model card](fase-4/model-card.md), pipeline e testes em [`fase-4/`](fase-4/) e apresentações executiva e técnica em [`fase-4/apresentacoes/`](fase-4/apresentacoes/). Score de turnover em 90 dias com três safras disjuntas, embargo, limiar herdado da safra anterior e controle estratificado: AUC 0,577, no teto do oráculo, e empate prático com a regra simples na mesma capacidade (11,24 × 11,33 casos capturados por 100).

5. **Crescer** — [`docs/fase-5-leitura.md`](docs/fase-5-leitura.md),
   [`python/gerar_candidatas.py`](python/gerar_candidatas.py),
   [`docs/fase-5-metodologia.md`](docs/fase-5-metodologia.md) e
   [`docs/fase-5-roteiro-visita.md`](docs/fase-5-roteiro-visita.md).
   A base `dados/candidatas.csv` é gerada pelo script e versionada
   para conferência imediata.
6. **Governar** — [`docs/fase-6-leitura.md`](docs/fase-6-leitura.md),
   [`docs/fase-6-desenho.md`](docs/fase-6-desenho.md)
   e o painel de metas em
   [`python/painel_metas.py`](python/painel_metas.py).
7. **Storytelling** — [`docs/fase-7-historia.md`](docs/fase-7-historia.md),
   que amarra os seis atos e declara as limitações em bloco.

Apresentações: `fase-4/apresentacoes/` (executiva e técnica, PPTX e PDF), `docs/fase-5-apresentacao-diretoria.pptx`,
`docs/fase-6-apresentacao-board.pptx` e
`docs/fase-7-apresentacao-atos.pptx`; história em PDF:
`docs/fase-7-historia.pdf`.

## Como rodar o essencial

Da raiz do projeto:

```bash
pip install -r requirements.txt
streamlit run python/painel_coortes.py   # painel das fases 1–3
streamlit run python/painel_metas.py     # painel da fase 6
```

Os scripts de análise rodam direto, por exemplo
`python python/raking.py` (fase 1) e `python fase-4/pipeline_fase4.py --dados dados/admissoes.csv --saida fase-4/resultados` (fase 4, com dependências próprias em `fase-4/requirements.txt` e testes em `fase-4/testes/`). Os geradores em `python/gerar_*.py` recriam as
bases sintéticas em `dados/` — cada número deste README pode ser
refeito a partir deles. Sem promessa além disso: não há serviço no
ar nem pipeline agendado; é um laboratório executável e documentado.

## Regras do projeto

- Dados 100% sintéticos ou públicos — população das cidades
  candidatas é IBGE 2025; o restante é sintético e rotulado.
  Nenhum dado real de empresa ou pessoa.
- Cada fase termina em artefato executável e documentado: leitura,
  código e, quando faz sentido, painel.
- Limitações declaradas na mesma voz das conquistas: efeitos
  plantados e recuperados, pesos declarados e não estimados,
  controle estratificado do score desenhado e ainda não estimado, sem efeito nem retorno financeiro alegados (só break-even em cenários), login do
  painel de metas simulado. O modelo não reduziu turnover; ele foi
  desenhado para ser medido. A cidade vencedora não foi escolhida;
  o pool de visitas foi defendido.

Os números mudam a cada empresa. O cuidado com eles, não.
