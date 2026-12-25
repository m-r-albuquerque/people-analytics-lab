"""Visuais da Fase 4 a partir de resultados/resultados.json (sem número manual)."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

BASE = Path(__file__).resolve().parent
R = json.loads((BASE / "resultados/resultados.json").read_text())
NAVY, CARD, GOLD, TEAL, TXT, MUT = "#0B1220", "#16233C", "#E8A33D", "#2FB3A6", "#F2F5FA", "#9FB0C7"
plt.rcParams.update({"figure.facecolor": NAVY, "axes.facecolor": NAVY,
                     "text.color": TXT, "axes.edgecolor": MUT, "axes.labelcolor": TXT,
                     "xtick.color": MUT, "ytick.color": MUT, "font.size": 11})

def salvar(fig, nome):
    # PNG em alta resolução (320 dpi ≈ 4x a largura de exibição na página,
    # ~856 px CSS) e SVG vetorial, que a página usa para nitidez total.
    fig.tight_layout()
    fig.savefig(BASE / "visuais" / nome, dpi=320, facecolor=NAVY)
    fig.savefig(BASE / "visuais" / (Path(nome).stem + ".svg"), facecolor=NAVY)
    plt.close(fig)

# 1. Linha do tempo operacional
# Rótulos maiores e semibold, no mesmo peso dos demais visuais: a 9,5pt
# regular eles ficavam finos e estranhos na largura de exibição da página.
fig, ax = plt.subplots(figsize=(11, 3.4)); ax.axis("off")
etapas = [("TREINO\n2023 · n=2.624", TEAL), ("RÓTULOS COMPLETAM\n2024-03-30", MUT),
          ("MODELO CONGELADO\n2024-04-01", GOLD),
          ("LIMIAR (só scores)\nabr–dez/2024 · n=2.012", TEAL),
          ("LIMIAR GLOBAL CONGELADO\n2024-12-31", GOLD),
          ("OPERAÇÃO / TESTE\njan–02/out/2025 · n=2.056", TEAL),
          ("DESFECHO\ndia 90", MUT)]
for i, (txt, cor) in enumerate(etapas):
    ax.scatter([i], [0], s=300, color=cor, zorder=3)
    ax.text(i, 0.15 if i % 2 == 0 else -0.15, txt, ha="center",
            va="bottom" if i % 2 == 0 else "top", fontsize=11.5,
            fontweight=600, linespacing=1.45)
ax.plot(range(len(etapas)), [0]*len(etapas), color=MUT, lw=2.5, zorder=1)
ax.set_title("Linha do tempo: três safras disjuntas, embargo de 90 dias por construção",
             fontsize=14, fontweight="bold", pad=24, loc="left")
ax.set_xlim(-0.6, len(etapas)-0.4); ax.set_ylim(-0.62, 0.68)
salvar(fig, "linha-do-tempo.png")

# 2. Teto do sinal
mod, ora, boo = (R["desenho_final_logistica_limiar_global"],
                 R["oraculo_teto_sinal"], R["boosting_contraste"])
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
for ax, chave, titulo, fmt in [
        (axes[0], "auc", "AUC fora da amostra temporal", "{:.3f}"),
        (axes[1], "captura_top20", "Captura de casos de turnover no top 20%", "{:.1%}")]:
    vals = [mod[chave], ora[chave], boo[chave]]
    bars = ax.bar(["Logística\n(modelo)", "Oráculo\n(risco verdadeiro)", "Boosting\n(contraste)"],
                  vals, color=[GOLD, TEAL, MUT])
    # Rótulo da linha de referência no vão entre barras, acima da linha e
    # com fundo da página, para não encostar na barra nem na linha tracejada.
    rotulo = {"facecolor": NAVY, "edgecolor": "none", "pad": 2}
    if chave == "auc":
        ax.axhline(0.5, color=MUT, ls="--", lw=1)
        ax.text(0.5, 0.512, "acaso", ha="center", va="bottom", fontsize=9,
                color=MUT, bbox=rotulo)
        ax.set_ylim(0.45, 0.65)
    else:
        ax.axhline(0.20, color=MUT, ls="--", lw=1)
        ax.text(0.5, 0.212, "aleatório", ha="center", va="bottom", fontsize=9,
                color=MUT, bbox=rotulo)
        ax.set_ylim(0, 0.34)
    for b, v in zip(bars, vals):
        ax.text(b.get_x()+b.get_width()/2, v+0.008, fmt.format(v).replace(".", ","),
                ha="center", fontweight="bold")
    ax.set_title(titulo, loc="left", fontsize=12)
fig.suptitle("Teto do sinal: o modelo já está onde o risco verdadeiro está",
             x=0.02, ha="left", fontsize=14, fontweight="bold")
salvar(fig, "teto-do-sinal.png")

# 3. Preço das escolhas (mesma capacidade)
alt = R["alternativas_mesma_capacidade"]
filas = [("Regra simples", alt["regra_simples"], MUT),
         ("Score, limiar global", alt["score_global"], GOLD),
         ("Oráculo, ranking global", alt["oraculo_global"], TEAL),
         ("Score, faixas por recorte", alt["score_recorte"], "#C65D4E"),
         ("Aleatória (esperada)", alt["aleatoria_esperada"], MUT)]
fig, ax = plt.subplots(figsize=(11, 4.4))
vals = [f[1]["capturadas_por_100"] for f in filas]
bars = ax.barh([f[0] for f in filas][::-1], vals[::-1],
               color=[f[2] for f in filas][::-1])
for b, v in zip(bars, vals[::-1]):
    ax.text(v+0.15, b.get_y()+b.get_height()/2, f"{v:.2f}".replace(".", ","),
            va="center", fontweight="bold")
ax.set_xlim(0, 13)
ax.set_xlabel("Casos de turnover capturados por 100 admissões, mesma capacidade (~72 check-ins/100)")
ax.set_title("Preço das escolhas: equalizar cobertura custa 0,97 caso de turnover capturado por 100",
             loc="left", fontsize=13)
salvar(fig, "preco-das-escolhas.png")

# 4. Cobertura como monitoramento
campus = pd.read_csv(BASE / "resultados/cobertura_campus.csv")
modo = pd.read_csv(BASE / "resultados/cobertura_modo_trabalho.csv")
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
for ax, df, col, titulo in [(axes[0], campus, "campus", "Sinalização alta por campus"),
                            (axes[1], modo, "modo_trabalho", "Sinalização alta por modo")]:
    bars = ax.bar(df[col], df.sinalizacao_alta*100, color=[GOLD if v == df.sinalizacao_alta.max()
                                                            else TEAL for v in df.sinalizacao_alta])
    for b, v in zip(bars, df.sinalizacao_alta*100):
        ax.text(b.get_x()+b.get_width()/2, v+1, f"{v:.1f}%".replace(".", ","),
                ha="center", fontweight="bold")
    ax.set_ylim(0, 52); ax.set_title(titulo, loc="left", fontsize=12)
    ax.tick_params(axis="x", rotation=18)
fig.suptitle("Auditoria de cobertura como monitoramento: concentração declarada, não equalizada",
             x=0.02, ha="left", fontsize=13, fontweight="bold")
salvar(fig, "cobertura-monitoramento.png")
print("visuais:", sorted(p.name for p in (BASE/'visuais').glob('*.png')))
