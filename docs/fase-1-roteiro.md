# Fase 1 — pipeline SQL de survey

## Objetivo
Provar, em SQL executável, o ciclo completo de uma pesquisa de clima: ingestão, limpeza, mart analítico, margem de erro, ponderação por não-resposta e proteção de células pequenas.

## Passos
1. Gerar base sintética de respondentes (Python, seed fixa) com campus, operação, modo de trabalho, tempo de casa e respostas Likert.
2. Criar schemas raw, staging e mart no PostgreSQL.
3. Testes de qualidade: duplicidades, fora de faixa, nulos por bloco.
4. Mart por recorte com n, média, % favorável, margem de erro e IC 95%.
5. Raking por campus e modo de trabalho para corrigir não-resposta.
6. Supressão de células com n abaixo do mínimo definido.
7. Dicionário de dados e checklist LGPD do desenho.
