"""Fase 4 — scoring de saída até 90 dias, refeito com rigor moderno.

Regressão logística explicável como modelo principal; validação por
corte temporal (treina no passado, testa no futuro), AUC, calibração
e lift. Score alto vira acompanhamento, nunca veto.
"""
from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

RAIZ = Path(__file__).resolve().parent.parent
base = pd.read_csv(RAIZ / "dados" / "base_modelagem.csv", parse_dates=["data_admissao"])

treino = base[base["data_admissao"] < "2025-01-01"]
teste = base[base["data_admissao"] >= "2025-01-01"]
print(f"treino {len(treino)} | teste {len(teste)}")

categoricas = ["campus", "operacao", "modo_trabalho", "escolaridade"]
numericas = ["salario_entrada"]
prep = ColumnTransformer([
    ("cat", OneHotEncoder(drop="first"), categoricas),
    ("num", StandardScaler(), numericas),
])
modelo = Pipeline([("prep", prep), ("lr", LogisticRegression(max_iter=1000))])
modelo.fit(treino[categoricas + numericas], treino["saiu_90"])

prob = modelo.predict_proba(teste[categoricas + numericas])[:, 1]
print(f"AUC teste: {roc_auc_score(teste['saiu_90'], prob):.3f}")

teste = teste.assign(prob=prob)
teste["decil"] = pd.qcut(teste["prob"], 10, labels=False)
print(teste.groupby("decil").agg(n=("saiu_90", "size"),
                                 prob_media=("prob", "mean"),
                                 saida_real=("saiu_90", "mean")).round(3))
