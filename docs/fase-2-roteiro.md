# Fase 2 — coortes em Python/pandas

> **Registro de desenho.** Documento de processo da fase 2, mantido como registro histórico do desenho; os resultados e a leitura vigente estão em `docs/fase-2-leitura.md`. Itens assinalados descrevem o desenho executado.

## Objetivo
Provar, em Python executável, a análise de desligamentos por safra que operei por anos: retenção por coorte de admissão, saída até 90 dias, curvas de sobrevivência e significância dos deltas.

## Passos
1. Gerar base sintética de admissões com data, campus, operação, modo de trabalho, salário de entrada, escolaridade e data de desligamento quando houver, com efeitos plantados. ✔
2. Carregar com pandas e montar a tabela de coortes por mês de admissão. ✔
3. Retenção em 30, 60, 90 e 180 dias, só com safras de janela completa (censura à direita). ✔
4. Curvas de sobrevivência (Kaplan-Meier) por modo de trabalho; campus comparado na saída até 90 dias. ✔
5. Teste de significância dos deltas entre grupos, com IC. ✔
6. Leitura executiva curta: onde a saída precoce se concentra e o que isso sugere (`docs/fase-2-leitura.md`). ✔
7. Dicionário de dados da fase e atualização do README. ✔

## Sinergia entre fases
Empresa fictícia única, mesmos campi/operações/modos da fase 1; fio narrativo no README; banco, schemas e dicionário compartilhados. Sete fases no total:
1. Pipeline SQL de survey (listening).
2. Coortes em Python/pandas.
3. Power BI/DAX em modelo estrela.
4. Scoring com validação temporal, calibração e auditoria de viés.
5. Geo com dados públicos: labor shed e MCDA com análise de sensibilidade.
6. Estrutura hierárquica, cascata de metas e sistema de controle de bônus.
7. Storytelling consolidado: história única da empresa fictícia, amarrando as seis fases anteriores.
