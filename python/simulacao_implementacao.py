"""Fase 4 — simulação prática de implementação do scoring.

Treina no passado (<2025) e simula a operação sobre a safra de 2025
como se ela estivesse entrando agora: score na admissão, faixas
dentro de cada recorte campus x modo (alta = top 20%, média =
20-50%, baixa = restante) e grupo de controle de 20% sorteado sem
exibição do score. A saída real da safra só entra no fim, para
medir retrospectivamente quanto a operação teria capturado — não é
efeito das ações, que só o grupo de controle mede em produção.
Score alto vira acompanhamento, nunca veto.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RAIZ = Path(__file__).resolve().parent.parent
base = pd.read_csv(RAIZ / "dados" / "base_modelagem.csv",
                   parse_dates=["data_admissao"])

treino = base[base["data_admissao"] < "2025-01-01"]
safra = base[base["data_admissao"] >= "2025-01-01"].copy()
print(f"treino {len(treino)} | safra simulada {len(safra)}")

categoricas = ["campus", "operacao", "modo_trabalho", "escolaridade"]
numericas = ["salario_entrada"]
prep = ColumnTransformer([
    ("cat", OneHotEncoder(drop="first"), categoricas),
    ("num", StandardScaler(), numericas),
])
modelo = Pipeline([("prep", prep), ("lr", LogisticRegression(max_iter=1000))])
modelo.fit(treino[categoricas + numericas], treino["saiu_90"])
safra["prob"] = modelo.predict_proba(safra[categoricas + numericas])[:, 1]

# Faixas dentro de cada recorte campus x modo (regra da auditoria de viés)
safra["pct_recorte"] = safra.groupby(["campus", "modo_trabalho"])["prob"] \
    .rank(pct=True)
safra["faixa"] = np.select(
    [safra["pct_recorte"] > 0.80, safra["pct_recorte"] > 0.50],
    ["alta", "media"], default="baixa")

# Grupo de controle: 20% sorteados dentro de cada faixa x recorte,
# semente fixa para a simulação ser reproduzível
rng = np.random.default_rng(42)
safra["sorteio"] = rng.random(len(safra))
safra["grupo"] = np.where(safra["sorteio"] < 0.20, "controle", "acompanhamento")

acoes = {
    "alta": "recrutamento: expectativas+deslocamento | treinamento: buddy, "
            "check-ins 7/30/60 | gestao: alinhamento semana 1, escala estavel",
    "media": "treinamento: check-in dia 30",
    "baixa": "rotina normal",
}
safra["acoes"] = safra["faixa"].map(acoes)
safra.loc[safra["grupo"] == "controle", "acoes"] = \
    "controle: score nao exibido, rotina normal"

resumo = safra.groupby("faixa").agg(
    n=("saiu_90", "size"), saida_real=("saiu_90", "mean"),
    saidas=("saiu_90", "sum")).reindex(["alta", "media", "baixa"])
resumo["pct_safra"] = resumo["n"] / len(safra)
resumo["pct_das_saidas"] = resumo["saidas"] / resumo["saidas"].sum()
print("\nFaixas na safra simulada (saida real = leitura retrospectiva):")
print(resumo.round(3))

# Carga operacional por 100 admissões, já descontado o controle
acomp = safra[safra["grupo"] == "acompanhamento"]
alta100 = (acomp["faixa"] == "alta").sum() / len(safra) * 100
media100 = (acomp["faixa"] == "media").sum() / len(safra) * 100
print(f"\nCarga por 100 admissoes: {alta100:.0f} faixa alta acompanhada, "
      f"{media100:.0f} faixa media, {20:.0f} controle")
print(f"Check-ins de treinamento por 100 admissoes: "
      f"{alta100 * 3 + media100:.0f} (alta 7/30/60 + media dia 30)")

print("\nFaixa alta acompanhada por recorte (n e saida retrospectiva):")
print(acomp[acomp["faixa"] == "alta"]
      .groupby(["campus", "modo_trabalho"])
      .agg(n=("saiu_90", "size"), saida_real=("saiu_90", "mean"))
      .round(3))

destino = RAIZ / "dados" / "lista_operacional_simulada.csv"
safra[["id_funcionario", "data_admissao", "campus", "modo_trabalho",
       "prob", "faixa", "grupo", "acoes"]].to_csv(destino, index=False)
print(f"\nLista operacional simulada salva em {destino} ({len(safra)} linhas)")
print("Em producao, a lista das areas nao mostra prob/faixa do controle.")
