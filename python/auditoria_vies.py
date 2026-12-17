"""Fase 4 — auditoria de viés do scoring por campus e modo de trabalho.

Compara, no teste temporal, a taxa de score alto e a saída real por
grupo. Diferença de taxa sem diferença de saída real é sinal de viés.
"""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RAIZ = Path(__file__).resolve().parent.parent
base = pd.read_csv(RAIZ / "dados" / "base_modelagem.csv", parse_dates=["data_admissao"])
treino = base[base["data_admissao"] < "2025-01-01"]
teste = base[base["data_admissao"] >= "2025-01-01"].copy()

categoricas = ["campus", "operacao", "modo_trabalho", "escolaridade"]
prep = ColumnTransformer([("cat", OneHotEncoder(drop="first"), categoricas),
                          ("num", StandardScaler(), ["salario_entrada"])])
modelo = Pipeline([("prep", prep), ("lr", LogisticRegression(max_iter=1000))])
modelo.fit(treino[categoricas + ["salario_entrada"]], treino["saiu_90"])
teste["prob"] = modelo.predict_proba(teste[categoricas + ["salario_entrada"]])[:, 1]
teste["score_alto"] = (teste["prob"] >= teste["prob"].quantile(0.8)).astype(int)

for grupo in ["campus", "modo_trabalho"]:
    print(teste.groupby(grupo).agg(n=("saiu_90", "size"),
                                   taxa_score_alto=("score_alto", "mean"),
                                   saida_real=("saiu_90", "mean")).round(3))
