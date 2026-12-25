# Fase 4 — Score de turnover em 90 dias: fila de acompanhamento, nunca veto

![Visual-assinatura da Fase 4](visuais/visual-assinatura-fase-4.png)

Projeto de machine learning aplicado a People Analytics: classificação
supervisionada de turnover em 90 dias (desligamento até 90 dias após a
admissão), com validação temporal, calibração e regra de uso governada.
O modelo é deliberadamente simples e explicável; o rigor está no
desenho — limiar herdado da safra anterior, embargo, controle
estratificado e auditoria de cobertura. Dados sintéticos.

**Resultado, sem inflar:** AUC 0,577 (IC95 0,549–0,605), captura de
26,2% dos casos de turnover no top 20%, lift 1,31, ECE 0,015. O oráculo
com o risco verdadeiro do gerador faz 0,577/26,2% — o modelo já está no
teto do sinal plantado. Na mesma capacidade (~72 check-ins/100), a fila
do score captura 11,24 casos de turnover por 100 admissões e a regra
simples declarada, 11,33: empate prático, declarado. Equalizar
cobertura por recorte custaria 0,97 caso capturado por 100. Break-even
central de 1,20 casos evitados por 100, em cenários; efeito do
acompanhamento desenhado, não medido; nenhum retorno realizado alegado.

## Como ler (2 minutos)

1. [`leitura-executiva.md`](leitura-executiva.md) — decisão, resultado,
   sucesso e retorno, limites.
2. [`fase-4.html`](fase-4.html) — página independente, lê-se sem as
   outras fases.
3. [`model-card.md`](model-card.md) — dados, features,
   hiperparâmetros, métricas, cobertura e reprodução.
4. [`apresentacoes/`](apresentacoes/) — executiva (8 slides) e técnica
   (13 slides), em PPTX e PDF.

## Como reproduzir

```text
pip install -r requirements.txt
python pipeline_fase4.py --dados ../dados/admissoes.csv --saida resultados
python -m unittest discover -s testes -v
python gerar_visuais.py
```

Três safras disjuntas (treino 2023; limiar com scores de abr–dez/2024,
sem rótulos dessa safra; operação/teste jan–02/out/2025), embargo de
90 dias por construção e verificável por datas, limiar global p50/p80
congelado em 2024-12-31, controle de 20% estratificado por faixa ×
campus × modo. O teste nunca escolhe o próprio limiar. Visuais gerados
só de `resultados/`, sem número manual; a página usa os SVG vetoriais.

Terminologia: em português, *turnover*; em material em inglês, o termo
usual é *attrition*.
