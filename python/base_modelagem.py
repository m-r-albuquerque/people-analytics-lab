"""Fase 4 — base de modelagem do scoring de saída até 90 dias.

Só variáveis conhecidas na admissão (sem vazamento), só admissões
com janela completa de 90 dias (censura tratada como na fase 2).
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
FIM_JANELA = pd.Timestamp("2025-12-31")

adm = pd.read_csv(RAIZ / "dados" / "admissoes.csv",
                  parse_dates=["data_admissao", "data_desligamento"])
adm["dias_ate_saida"] = (adm["data_desligamento"] - adm["data_admissao"]).dt.days
adm = adm[adm["data_admissao"] <= FIM_JANELA - pd.Timedelta(days=90)].copy()
adm["saiu_90"] = (adm["dias_ate_saida"] <= 90).astype(int)

base = adm[["id_funcionario", "data_admissao", "campus", "operacao",
            "modo_trabalho", "escolaridade", "salario_entrada", "saiu_90"]]

destino = RAIZ / "dados" / "base_modelagem.csv"
base.to_csv(destino, index=False)
print(f"{len(base)} linhas, taxa de saída até 90 dias: {base['saiu_90'].mean():.1%}")
print(base.groupby("modo_trabalho")["saiu_90"].mean().mul(100).round(1))
