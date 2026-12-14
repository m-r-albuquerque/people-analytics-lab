"""Fase 2 — análise de coortes (safras) de admissão.

Lê dados/admissoes.csv, gerado por gerar_admissoes_sinteticas.py.

Ponto metodológico central: censura à direita.
Quem foi admitido em dez/2025 não teve 90 dias para sair até o fim da
janela (31/12/2025). Incluir essas pessoas no denominador da retenção
de 90 dias inflaria a retenção das safras recentes. Por isso, para cada
horizonte (30/60/90/180 dias), só entram admissões com janela completa
de observação até aquele horizonte. Nas curvas de sobrevivência
(Kaplan-Meier), quem não saiu entra como censurado no tempo observado.
"""
import math
import sys
from pathlib import Path

import pandas as pd

FIM_JANELA = pd.Timestamp("2025-12-31")  # mesmo FIM do gerador
HORIZONTES = [30, 60, 90, 180]


def carregar(caminho: Path) -> pd.DataFrame:
    df = pd.read_csv(caminho, parse_dates=["data_admissao", "data_desligamento"])
    df["saiu"] = df["data_desligamento"].notna()
    # tempo até a saída; para quem ficou, tempo observado até o fim da janela
    df["tempo_observado"] = (
        df["data_desligamento"].fillna(FIM_JANELA) - df["data_admissao"]
    ).dt.days
    df["safra"] = df["data_admissao"].dt.to_period("M").astype(str)
    df["faixa_salario"] = pd.cut(
        df["salario_entrada"], bins=[0, 1900, float("inf")],
        labels=["até R$ 1.900", "acima de R$ 1.900"],
    )
    return df


def retencao_por_horizonte(df: pd.DataFrame) -> pd.DataFrame:
    linhas = []
    for h in HORIZONTES:
        elegiveis = df[df["data_admissao"] <= FIM_JANELA - pd.Timedelta(days=h)]
        saiu_ate = elegiveis["saiu"] & (elegiveis["tempo_observado"] <= h)
        linhas.append({
            "horizonte_dias": h,
            "elegiveis": len(elegiveis),
            "sairam_ate": int(saiu_ate.sum()),
            "retencao_%": round(100 * (1 - saiu_ate.mean()), 1),
        })
    return pd.DataFrame(linhas)


def saida_90_por_grupo(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    elegiveis = df[df["data_admissao"] <= FIM_JANELA - pd.Timedelta(days=90)].copy()
    elegiveis["saiu_90"] = elegiveis["saiu"] & (elegiveis["tempo_observado"] <= 90)
    tab = (
        elegiveis.groupby(coluna, observed=True)["saiu_90"]
        .agg(admissoes="size", saidas_90="sum", taxa_saida_90="mean")
        .reset_index()
    )
    tab["taxa_saida_90_%"] = (100 * tab["taxa_saida_90"]).round(1)
    return tab.drop(columns="taxa_saida_90")


def diferenca_proporcoes(df: pd.DataFrame, coluna: str, a, b) -> dict:
    """Diferença da taxa de saída até 90 dias entre dois grupos, com IC 95%."""
    elegiveis = df[df["data_admissao"] <= FIM_JANELA - pd.Timedelta(days=90)].copy()
    elegiveis["saiu_90"] = elegiveis["saiu"] & (elegiveis["tempo_observado"] <= 90)
    ga = elegiveis[elegiveis[coluna] == a]["saiu_90"]
    gb = elegiveis[elegiveis[coluna] == b]["saiu_90"]
    pa, pb = ga.mean(), gb.mean()
    erro = math.sqrt(pa * (1 - pa) / len(ga) + pb * (1 - pb) / len(gb))
    z = (pa - pb) / erro
    p = 2 * (1 - 0.5 * (1 + math.erf(abs(z) / math.sqrt(2))))
    return {
        "comparacao": f"{a} vs {b}",
        "taxa_a_%": round(100 * pa, 1),
        "taxa_b_%": round(100 * pb, 1),
        "diferenca_pp": round(100 * (pa - pb), 1),
        "ic95_pp": f"[{100 * (pa - pb - 1.96 * erro):.1f}; {100 * (pa - pb + 1.96 * erro):.1f}]",
        "p": "<0,001" if p < 0.001 else f"{p:.3f}".replace(".", ","),
    }


def kaplan_meier(df: pd.DataFrame, coluna: str) -> pd.DataFrame:
    """Sobrevivência estimada nos horizontes, por grupo (com censura)."""
    linhas = []
    for grupo, g in df.groupby(coluna, observed=True):
        sobrevivencia = 1.0
        tempos_saida = sorted(g.loc[g["saiu"], "tempo_observado"].unique())
        pontos = {}
        for t in tempos_saida:
            em_risco = (g["tempo_observado"] >= t).sum()
            saidas = ((g["tempo_observado"] == t) & g["saiu"]).sum()
            if em_risco > 0:
                sobrevivencia *= 1 - saidas / em_risco
            for h in HORIZONTES + [365]:
                if t <= h:
                    pontos[h] = sobrevivencia
        linha = {coluna: grupo}
        for h in HORIZONTES + [365]:
            linha[f"S({h}d)_%"] = round(100 * pontos.get(h, sobrevivencia), 1)
        linhas.append(linha)
    return pd.DataFrame(linhas)


def main() -> None:
    padrao = Path(__file__).resolve().parent.parent / "dados" / "admissoes.csv"
    caminho = Path(sys.argv[1]) if len(sys.argv) > 1 else padrao
    df = carregar(caminho)
    print(f"{len(df)} admissões | {int(df['saiu'].sum())} desligamentos na janela\n")

    print("Retenção por horizonte (só safras com janela completa):")
    print(retencao_por_horizonte(df).to_string(index=False), "\n")

    print("Saída até 90 dias por modo de trabalho:")
    print(saida_90_por_grupo(df, "modo_trabalho").to_string(index=False), "\n")

    print("Saída até 90 dias por campus:")
    print(saida_90_por_grupo(df, "campus").to_string(index=False), "\n")

    print("Saída até 90 dias por faixa de salário de entrada:")
    print(saida_90_por_grupo(df, "faixa_salario").to_string(index=False), "\n")

    print("Diferenças (saída até 90 dias):")
    for comp in [
        diferenca_proporcoes(df, "modo_trabalho", "Presencial", "Remoto"),
        diferenca_proporcoes(df, "campus", "Natal", "São Paulo"),
        diferenca_proporcoes(df, "faixa_salario", "até R$ 1.900", "acima de R$ 1.900"),
    ]:
        print(" ", comp)

    print("\nCurvas de sobrevivência (Kaplan-Meier) por modo de trabalho:")
    print(kaplan_meier(df, "modo_trabalho").to_string(index=False))


if __name__ == "__main__":
    main()
