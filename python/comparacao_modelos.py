"""Fase 4 — regressão logística vs. gradient boosting, mesmo corte temporal.

A logística é o modelo principal (explicável); o gradient boosting é
a régua: se ele não ganha de forma relevante, ficamos com o simples.
"""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RAIZ = Path(__file__).resolve().parent.parent
base = pd.read_csv(RAIZ / "dados" / "base_modelagem.csv", parse_dates=["data_admissao"])
treino = base[base["data_admissao"] < "2025-01-01"]
teste = base[base["data_admissao"] >= "2025-01-01"].copy()

categoricas = ["campus", "operacao", "modo_trabalho", "escolaridade"]
colunas = categoricas + ["salario_entrada"]
prep = ColumnTransformer([("cat", OneHotEncoder(drop="first"), categoricas),
                          ("num", StandardScaler(), ["salario_entrada"])])

modelos = {
    "regressao_logistica": LogisticRegression(max_iter=1000),
    "gradient_boosting": HistGradientBoostingClassifier(random_state=42),
}
for nome, estimador in modelos.items():
    modelo = Pipeline([("prep", prep), ("clf", estimador)])
    modelo.fit(treino[colunas], treino["saiu_90"])
    prob = modelo.predict_proba(teste[colunas])[:, 1]
    decil = pd.qcut(prob, 10, labels=False)
    lift = teste.groupby(decil)["saiu_90"].mean()
    print(f"{nome}: AUC {roc_auc_score(teste['saiu_90'], prob):.3f} | "
          f"decil baixo {lift.iloc[0]:.1%} | decil alto {lift.iloc[-1]:.1%}")
