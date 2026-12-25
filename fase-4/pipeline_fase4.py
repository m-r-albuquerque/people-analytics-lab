"""Fase 4 carro-chefe — pipeline único de ML aplicado (P3).

Classificação binária supervisionada de turnover até 90 dias, decidida na
admissão. Três safras disjuntas (treino 2023, limiar abr-dez/2024,
operação jan-out/2025), embargo de 90 dias por construção, limiar
global p80/p50 da safra anterior, auditoria de cobertura como
monitoramento (não equalização), controle de 20% estratificado.
Score ordena fila de acompanhamento; nunca é veto.
Efeito do acompanhamento: desenhado, não medido. Retorno financeiro:
só cenários e break-even, nenhum realizado alegado.
"""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEMENTE = 42
CORTE_JANELA = pd.Timestamp("2025-10-02")  # admissão + 90d <= 2025-12-31
TREINO_FIM = pd.Timestamp("2023-12-31")
MODELO_CONGELADO = pd.Timestamp("2024-04-01")  # rótulos 2023 completam 2024-03-30
LIMIAR_INI, LIMIAR_FIM = pd.Timestamp("2024-04-01"), pd.Timestamp("2024-12-31")
TESTE_INI = pd.Timestamp("2025-01-01")
CATS = ["campus", "operacao", "modo_trabalho", "escolaridade", "faixa_salarial"]

def faixa_salarial(s):
    return pd.cut(s, [-np.inf, 1900, 2500, np.inf],
                  labels=["Até R$ 1.900", "R$ 1.901-2.500", "Acima de R$ 2.500"]).astype(str)

def carregar(caminho):
    b = pd.read_csv(caminho, parse_dates=["data_admissao", "data_desligamento"])
    b["dias_ate_saida"] = (b.data_desligamento - b.data_admissao).dt.days
    b["janela_completa_90"] = b.data_admissao <= CORTE_JANELA
    b["saiu_90"] = (b.dias_ate_saida <= 90).astype(int)
    b["faixa_salarial"] = faixa_salarial(b.salario_entrada)
    return b

def safras(b):
    completa = b[b.janela_completa_90]
    treino = completa[completa.data_admissao <= TREINO_FIM].copy()
    limiar = b[(b.data_admissao >= LIMIAR_INI) & (b.data_admissao <= LIMIAR_FIM)].copy()
    teste = completa[completa.data_admissao >= TESTE_INI].copy()
    return treino, limiar, teste

def modelo(salario_linear=False, boosting=False):
    if salario_linear:
        prep = ColumnTransformer([
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), CATS[:-1]),
            ("num", StandardScaler(), ["salario_entrada"])])
        cols = CATS[:-1] + ["salario_entrada"]
    else:
        prep = ColumnTransformer([
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), CATS)])
        cols = CATS
    clf = (HistGradientBoostingClassifier(random_state=SEMENTE) if boosting
           else LogisticRegression(max_iter=1000, alpha=1.0, solver="lbfgs"))
    return Pipeline([("prep", prep), ("clf", clf)]), cols

def ece(y, p, bins=10):
    df = pd.DataFrame({"y": y, "p": p})
    df["bin"] = pd.qcut(df.p, bins, labels=False, duplicates="drop")
    g = df.groupby("bin").agg(n=("y", "size"), prob=("p", "mean"), real=("y", "mean"))
    return float((g.n / len(df) * (g.prob - g.real).abs()).sum()), g.reset_index()

def auc_ic(y, p, n_boot=1000):
    rng = np.random.default_rng(SEMENTE); y = np.asarray(y); p = np.asarray(p)
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(y), len(y))
        if len(np.unique(y[idx])) == 2:
            vals.append(roc_auc_score(y[idx], p[idx]))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]

def metricas(y, p, desempate=None):
    """AUC, captura/lift no top 20% e ECE.

    Empates de score no corte do top 20% são desempatados por
    `desempate` crescente (data de admissão: quem entrou antes, entra
    antes na fila, mesma regra de _faixas_por_ranking). Sem desempate,
    ordem estável original. Nunca a ordem interna do argsort, que
    varia entre versões/plataformas e mudava a captura do oráculo
    (poucos valores distintos de risco) conforme a máquina.
    """
    y = np.asarray(y); p = np.asarray(p); n_top = int(round(.2 * len(y)))
    if desempate is None:
        ordem = np.argsort(-p, kind="stable")
    else:
        d = np.asarray(desempate)
        ordem = np.lexsort((d, -p))
    top = ordem[:n_top]
    e, cal = ece(y, p)
    return {"auc": float(roc_auc_score(y, p)), "auc_ic95": auc_ic(y, p),
            "captura_top20": float(y[top].sum() / y.sum()),
            "lift_top20": float(y[top].mean() / y.mean()),
            "saida_top20": float(y[top].mean()), "ece": e}, cal

def limiares(limiar):
    """Quantis p50/p80 por campus x modo; reserva por modo se n<100."""
    out = {}
    for (campus, modo), g in limiar.groupby(["campus", "modo_trabalho"]):
        fonte = g if len(g) >= 100 else limiar[limiar.modo_trabalho == modo]
        out[f"{campus}|{modo}"] = {"n_limiar": int(len(g)), "reserva_modo": bool(len(g) < 100),
            "p50": float(fonte.prob.quantile(.5)), "p80": float(fonte.prob.quantile(.8))}
    return out

def atribuir_faixa(df, lims):
    def f(r):
        l = lims[f"{r.campus}|{r.modo_trabalho}"]
        return "alta" if r.prob >= l["p80"] else "media" if r.prob >= l["p50"] else "baixa"
    return df.apply(f, axis=1)

def limiar_global(limiar):
    """Quantis p50/p80 globais dos scores da safra de limiar (sem rótulos)."""
    return {"n_limiar": int(len(limiar)), "p50": float(limiar.prob.quantile(.5)),
            "p80": float(limiar.prob.quantile(.8))}

def atribuir_faixa_global(df, lim):
    return pd.cut(df.prob, [-np.inf, lim["p50"], lim["p80"], np.inf],
                  labels=["baixa", "media", "alta"], right=False).astype(str)

def risco_oraculo(df):
    """Risco verdadeiro de turnover <=90d do gerador sintético documentado.

    Base 22%; presencial +10 p.p.; Natal +6; salário < R$ 1.900 +8;
    superior completo -4. Dado o evento, 80% dos prazos plantados
    (15/45/75 dias, jitter +-7) caem até 90 dias. Só para medir o
    teto do sinal em dados sintéticos; não é feature do modelo.
    """
    risco = (0.22 + 0.10*(df.modo_trabalho == "Presencial")
             + 0.06*(df.campus == "Natal")
             + 0.08*(df.salario_entrada < 1900)
             - 0.04*(df.escolaridade == "Superior completo"))
    return 0.8 * risco

def controle_estratificado(df, taxa=.2):
    """Alocação exata por maior resto entre estratos faixa x campus x modo."""
    df = df.copy(); df["controle"] = False
    estratos = list(df.groupby(["faixa", "campus", "modo_trabalho"]).groups.items())
    alvo_total = int(round(taxa * len(df)))
    cotas = [(k, idx, taxa * len(idx)) for k, idx in estratos]
    aloc = {k: int(math.floor(c)) for k, _, c in cotas}
    resto = alvo_total - sum(aloc.values())
    for k, _, c in sorted(cotas, key=lambda x: x[2] - math.floor(x[2]), reverse=True)[:resto]:
        aloc[k] += 1
    rng = np.random.default_rng(SEMENTE)
    linhas = []
    for k, idx, _ in cotas:
        escolhidos = rng.choice(np.asarray(idx), size=aloc[k], replace=False)
        df.loc[escolhidos, "controle"] = True
        linhas.append({"faixa": k[0], "campus": k[1], "modo": k[2], "n": len(idx),
                       "controle_n": aloc[k], "controle_pct": aloc[k] / len(idx)})
    return df, pd.DataFrame(linhas)

def fila(df, faixa_col="faixa"):
    """Check-ins exibidos (sem controle) e casos de turnover capturados na fila."""
    exib = df[~df.controle]
    checkins = int((exib[faixa_col] == "alta").sum() * 3 + (exib[faixa_col] == "media").sum())
    capturadas = int(exib.loc[exib[faixa_col].isin(["alta", "media"]), "saiu_90"].sum())
    return {"checkins_por_100": checkins / len(df) * 100,
            "capturadas_por_100": capturadas / len(df) * 100,
            "capturadas_por_checkin": capturadas / checkins if checkins else None}

def _fila_com_controle(df, faixa_col):
    """Fila com controle de 20% estratificado faixa x campus x modo."""
    d = df.copy(); d["faixa"] = d[faixa_col]
    d, _ = controle_estratificado(d)
    return fila(d)

def _faixas_por_ranking(df, prob_col):
    """Top 20% alta, próximos 30% média, resto baixa (mesma capacidade)."""
    n = len(df); n_alta, n_media = int(round(.2*n)), int(round(.3*n))
    ordem = df.sort_values([prob_col, "data_admissao"], ascending=[False, True]).index
    faixa = pd.Series("baixa", index=df.index)
    faixa.loc[ordem[:n_alta]] = "alta"
    faixa.loc[ordem[n_alta:n_alta+n_media]] = "media"
    return faixa

def alternativas(teste, lims_recorte):
    """Mesma capacidade (~72 check-ins/100) para todas as filas."""
    n = len(teste)
    recorte = teste.copy()
    recorte["faixa_recorte"] = atribuir_faixa(recorte, lims_recorte)
    regra = teste.copy()
    regra["prioridade"] = ((regra.modo_trabalho == "Presencial") * 2 +
                           (regra.faixa_salarial == "Até R$ 1.900"))
    regra["faixa_regra"] = _faixas_por_ranking(
        regra.assign(p=regra.prioridade), "p")
    oraculo = teste.copy()
    oraculo["prob_oraculo"] = risco_oraculo(oraculo)
    oraculo["faixa_oraculo"] = _faixas_por_ranking(oraculo, "prob_oraculo")
    taxa = teste.saiu_90.mean()
    aleatoria = {"checkins_por_100": 72.0,
                 "capturadas_por_100": float(.8 * .5 * taxa * 100)}
    aleatoria["capturadas_por_checkin"] = aleatoria["capturadas_por_100"] / 72
    return {"score_global": fila(teste),
            "score_recorte": _fila_com_controle(recorte, "faixa_recorte"),
            "regra_simples": _fila_com_controle(regra, "faixa_regra"),
            "oraculo_global": _fila_com_controle(oraculo, "faixa_oraculo"),
            "aleatoria_esperada": aleatoria}

def poder_mde(teste):
    alta = teste[teste.faixa == "alta"]
    n_t = int((~alta.controle).sum()); n_c = int(alta.controle.sum())
    p = float(alta.saiu_90.mean())
    se = math.sqrt(p*(1-p)*(1/n_t + 1/n_c))
    mde = (1.96 + 0.84) * se  # alfa 5% bicaudal, poder 80%
    return {"n_alta_exibida": n_t, "n_alta_controle": n_c, "saida_alta": p,
            "mde_pp": mde*100, "mde_relativo": mde/p}

def break_even(teste, alt):
    salario = float(teste.salario_entrada.mean()); linhas = []
    saidas_alta_100 = float(teste[(teste.faixa=="alta") & (~teste.controle)].saiu_90.sum()
                            / len(teste) * 100)
    for mult in [.5, 1, 2]:
        for hora in [50, 75, 100]:
            custo100 = alt["score_global"]["checkins_por_100"] * .5 * hora
            evitadas = custo100 / (mult * salario)
            linhas.append({"reposicao_x_salario": mult, "valor_hora": hora,
                "salario_medio_teste": salario, "custo_operacao_por_100": custo100,
                "saidas_evitadas_break_even_por_100": evitadas,
                "reducao_relativa_exigida_alta": evitadas / saidas_alta_100})
    return pd.DataFrame(linhas)

def fairness(teste):
    tabelas = {}
    for dim in ["campus", "modo_trabalho", "operacao", "escolaridade", "faixa_salarial"]:
        linhas = []
        for valor, g in teste.groupby(dim):
            alta = g[g.faixa == "alta"]
            linhas.append({dim: valor, "n": len(g), "sinalizacao_alta": (g.faixa=="alta").mean(),
                "saida_real": g.saiu_90.mean(), "prob_media": g.prob.mean(),
                "precisao_alta": alta.saiu_90.mean() if len(alta) else None,
                "captura_alta": alta.saiu_90.sum()/g.saiu_90.sum() if g.saiu_90.sum() else None,
                "suprimir": len(g) < 30})
        tabelas[dim] = pd.DataFrame(linhas)
    return tabelas

def pesos(modelo_):
    nomes = modelo_.named_steps["prep"].get_feature_names_out()
    coefs = modelo_.named_steps["clf"].coef_[0]
    return pd.DataFrame({"feature": nomes, "coeficiente": coefs,
                         "odds_ratio": np.exp(coefs)}).sort_values("coeficiente", ascending=False)

def antes(b):
    """Método anterior: treino <2025, salário linear, limiar p80 do próprio teste."""
    completa = b[b.janela_completa_90]
    treino = completa[completa.data_admissao < TESTE_INI]
    teste = completa[completa.data_admissao >= TESTE_INI].copy()
    m, cols = modelo(salario_linear=True); m.fit(treino[cols], treino.saiu_90)
    teste["prob"] = m.predict_proba(teste[cols])[:, 1]
    met, _ = metricas(teste.saiu_90, teste.prob, teste.data_admissao)
    lim = teste.prob.quantile(.8); teste["sinalizado"] = teste.prob >= lim
    rng = np.random.default_rng(SEMENTE)
    teste["controle"] = rng.random(len(teste)) < .2
    return {**met, "n_treino": len(treino), "n_teste": len(teste),
            "limiar_p80_teste": float(lim),
            "sinalizacao_por_campus": teste.groupby("campus").sinalizado.mean().to_dict(),
            "sinalizacao_por_modo": teste.groupby("modo_trabalho").sinalizado.mean().to_dict(),
            "controle_pct": float(teste.controle.mean())}

def executar(dados, saida):
    b = carregar(dados); treino, limiar, teste = safras(b)
    m, cols = modelo(); m.fit(treino[cols], treino.saiu_90)
    limiar["prob"] = m.predict_proba(limiar[cols])[:, 1]
    teste["prob"] = m.predict_proba(teste[cols])[:, 1]
    lims_recorte = limiares(limiar); lim_g = limiar_global(limiar)
    teste["faixa"] = atribuir_faixa_global(teste, lim_g)
    teste["faixa_recorte"] = atribuir_faixa(teste, lims_recorte)
    teste, equilibrio = controle_estratificado(teste)
    met, cal = metricas(teste.saiu_90, teste.prob, teste.data_admissao)
    mb, colsb = modelo(boosting=True); mb.fit(treino[colsb], treino.saiu_90)
    prob_b = mb.predict_proba(teste[colsb])[:, 1]
    met_b, cal_b = metricas(teste.saiu_90, prob_b, teste.data_admissao)
    alt = alternativas(teste, lims_recorte); be = break_even(teste, alt); fair = fairness(teste)
    met_oraculo, _ = metricas(teste.saiu_90, risco_oraculo(teste), teste.data_admissao)
    resultado = {
        "populacao": {"admissoes": len(b), "janela_completa": int(b.janela_completa_90.sum()),
                      "saida_90": float(b.loc[b.janela_completa_90, "saiu_90"].mean())},
        "safras": {"treino_n": len(treino), "limiar_n": len(limiar), "teste_n": len(teste),
                   "treino": "2023-01-01 a 2023-12-31", "modelo_congelado": str(MODELO_CONGELADO.date()),
                   "limiar": "2024-04-01 a 2024-12-31", "teste": "2025-01-01 a 2025-10-02"},
        "antes_p3": antes(b),
        "desenho_final_logistica_limiar_global": {**met, "faixas": teste.faixa.value_counts(normalize=True).to_dict(),
            "sinalizacao_por_campus": teste.assign(s=teste.faixa=="alta").groupby("campus").s.mean().to_dict(),
            "sinalizacao_por_modo": teste.assign(s=teste.faixa=="alta").groupby("modo_trabalho").s.mean().to_dict(),
            "controle_pct": float(teste.controle.mean()),
            "controle_desvio_max_pp": float((equilibrio.controle_pct-.2).abs().max()*100)},
        "boosting_contraste": met_b, "oraculo_teto_sinal": met_oraculo,
        "limiar_global": lim_g, "limiares_recorte_comparacao": lims_recorte, "alternativas_mesma_capacidade": alt,
        "poder_controle": poder_mde(teste),
        "hiperparametros": {"logistica": {"alpha": 1.0, "solver": "lbfgs", "max_iter": 1000},
                            "boosting": {"random_state": SEMENTE, "padrao_sklearn": True},
                            "semente": SEMENTE},
        "preco_das_escolhas": {
            "equalizar_cobertura_por_recorte_capturadas_por_100":
                alt["score_recorte"]["capturadas_por_100"] - alt["score_global"]["capturadas_por_100"],
            "leitura": "Diferença negativa = custo em captura da equalização; "
                       "auditoria de cobertura segue como monitoramento."},
        "limites": ["Efeito do acompanhamento desenhado, não medido.",
                    "Retorno só em cenários/break-even; nenhum realizado alegado.",
                    "Auditoria de cobertura operacional, sem atributos protegidos."]}
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True)
    (saida/"resultados.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2))
    cal.to_csv(saida/"calibracao_logistica.csv", index=False)
    cal_b.to_csv(saida/"calibracao_boosting.csv", index=False)
    pesos(m).to_csv(saida/"pesos_odds_ratio.csv", index=False)
    equilibrio.to_csv(saida/"equilibrio_controle.csv", index=False)
    be.to_csv(saida/"break_even_cenarios.csv", index=False)
    for nome, tab in fair.items():
        tab.to_csv(saida/f"cobertura_{nome}.csv", index=False)
    teste.to_csv(saida/"teste_com_faixa_controle.csv", index=False)
    return resultado

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--dados", required=True)
    ap.add_argument("--saida", default="resultados"); a = ap.parse_args()
    print(json.dumps(executar(a.dados, a.saida), ensure_ascii=False, indent=2))
