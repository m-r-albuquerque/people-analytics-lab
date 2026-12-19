"""Fase 4 — diagnóstico para stakeholders: onde a saída precoce se
concentra e quantas reposições cada recorte exige para manter 100
pessoas após 90 dias."""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
base = pd.read_csv(RAIZ / "dados" / "base_modelagem.csv")

for grupo in ["campus", "modo_trabalho", ["campus", "modo_trabalho"]]:
    diag = base.groupby(grupo).agg(n=("saiu_90", "size"), saida_90=("saiu_90", "mean"))
    diag["reposicoes_por_100"] = (diag["saida_90"] / (1 - diag["saida_90"]) * 100).round(1)
    diag["saida_90"] = (diag["saida_90"] * 100).round(1)
    print(diag.sort_values("saida_90", ascending=False))
