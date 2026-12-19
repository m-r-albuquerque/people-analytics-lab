"""Fase 6 — motor de metas e bônus: alcance, faixas, travas e fechamento.

Lê a base consolidada produzida pela importação do template
(dados/metas_consolidadas.csv) e a estrutura hierárquica
(dados/estrutura.csv), calcula o fechamento anual por unidade e grava:
- dados/fechamento_bonus.csv: score, fator, travas aplicadas e bônus
  calculado por papel gestor;
- dados/resumo_fechamento.md: leitura executiva do fechamento.

Regras, declaradas antes do cálculo:
- Alcance quantitativo: resultado/meta quando maior é melhor;
  meta/resultado quando menor é melhor. Teto de leitura em 130%.
- Item qualitativo: nota de 1 a 5 convertida em alcance pela tabela
  1→40%, 2→70%, 3→90%, 4→105%, 5→120%.
- Fator de pagamento por meta, sobre o alcance: abaixo de 80% paga 0;
  de 80% a 100% interpola de 0,40 a 1,00; de 100% a 130% interpola de
  1,00 a 1,30; acima de 130% permanece 1,30.
- Fator bruto da unidade: média dos fatores ponderada pelos pesos.
- Travas, aplicadas nesta ordem e registradas por unidade:
  1. trava corporativa: alcance ponderado da empresa abaixo de 85%
     limita o fator a 0,50; entre 85% e 95%, limita a 0,85;
  2. trava de qualidade: alcance de QA ou SLA abaixo de 90% limita o
     fator a 0,70, onde essas metas existem;
  3. trava qualitativa: média das notas abaixo de 3,0 reduz o fator
     à metade; avaliação qualitativa incompleta retém o bônus
     (fator 0 e status pendente) até a regularização.
- Bônus calculado: salário mensal sintético × 12 × bônus alvo do nível
  × fator final. Valores são sintéticos e servem ao exercício.

Rodar da raiz do projeto:
    python python/motor_metas_bonus.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
TETO_ALCANCE = 130.0
PISO_PAGAMENTO = 80.0
NOTA_PARA_ALCANCE = {1: 40.0, 2: 70.0, 3: 90.0, 4: 105.0, 5: 120.0}


def alcance_quantitativo(meta, resultado, direcao):
    if pd.isna(meta) or pd.isna(resultado) or meta == 0 or resultado == 0:
        return np.nan
    if direcao == "menor_melhor":
        return meta / resultado * 100
    return resultado / meta * 100


def fator_pagamento(alcance):
    """Curva de pagamento por meta, com piso e teto declarados."""
    if pd.isna(alcance) or alcance < PISO_PAGAMENTO:
        return 0.0
    if alcance <= 100:
        return 0.40 + (alcance - 80) / 20 * 0.60
    if alcance <= TETO_ALCANCE:
        return 1.00 + (alcance - 100) / 30 * 0.30
    return 1.30


def calcular_por_meta(consolidadas):
    base = consolidadas.copy()
    alcances = []
    for _, linha in base.iterrows():
        if linha["tipo"] == "qualitativa":
            nota = linha.get("nota_qualitativa")
            alcances.append(NOTA_PARA_ALCANCE.get(int(nota), np.nan)
                            if pd.notna(nota) else np.nan)
        else:
            alcances.append(alcance_quantitativo(
                linha["meta"], linha["resultado"], linha["direcao"]))
    base["alcance_pct"] = np.round(alcances, 2)
    base["alcance_teto_pct"] = base["alcance_pct"].clip(upper=TETO_ALCANCE)
    base["fator_meta"] = base["alcance_pct"].map(fator_pagamento).round(4)
    return base


def fechar(consolidadas, estrutura):
    por_meta = calcular_por_meta(consolidadas)
    # alcance corporativo alimenta a trava corporativa
    empresa = por_meta[por_meta["unidade_id"] == "EMP"]
    alcance_empresa = float(np.average(
        empresa["alcance_teto_pct"].fillna(0), weights=empresa["peso_pct"]))
    if alcance_empresa < 85:
        teto_corporativo = 0.50
    elif alcance_empresa < 95:
        teto_corporativo = 0.85
    else:
        teto_corporativo = 1.30

    linhas = []
    info = estrutura.set_index("unidade_id")
    for unidade_id, grupo in por_meta.groupby("unidade_id"):
        if unidade_id not in info.index:
            continue
        unidade = info.loc[unidade_id]
        quant = grupo[grupo["tipo"] == "quantitativa"]
        quali = grupo[grupo["tipo"] == "qualitativa"]
        alcance_pond = float(np.average(
            grupo["alcance_teto_pct"].fillna(0), weights=grupo["peso_pct"]))
        fator_bruto = float(np.average(
            grupo["fator_meta"].fillna(0), weights=grupo["peso_pct"]))
        fator = fator_bruto
        travas = []
        if unidade_id != "EMP" and fator > teto_corporativo:
            fator = teto_corporativo
            travas.append(f"corporativa (empresa {alcance_empresa:.1f}%)")
        criticas = quant[quant["meta_id"].isin(["QA", "SLA"])]
        if len(criticas) and (criticas["alcance_pct"] < 90).any() and fator > 0.70:
            fator = 0.70
            travas.append("qualidade (QA/SLA abaixo de 90%)")
        notas = quali["nota_qualitativa"].dropna()
        media_quali = float(notas.mean()) if len(notas) else np.nan
        status = "fechado"
        if len(notas) < len(quali):
            fator = 0.0
            status = "pendente: avaliação qualitativa incompleta"
            travas.append("retenção por avaliação incompleta")
        elif media_quali < 3.0:
            fator *= 0.5
            travas.append(f"qualitativa (média {media_quali:.2f} abaixo de 3,0)")
        salario = unidade.get("salario_mensal_sintetico")
        bonus_alvo_pct = unidade.get("bonus_alvo_pct")
        if pd.notna(salario) and pd.notna(bonus_alvo_pct):
            bonus_alvo = float(salario) * 12 * float(bonus_alvo_pct) / 100
            bonus = bonus_alvo * fator
        else:
            bonus_alvo = bonus = np.nan
        linhas.append({
            "unidade_id": unidade_id, "unidade": unidade["unidade"],
            "nivel": unidade["nivel"], "diretoria": unidade["diretoria"],
            "area": unidade["area"], "campus": unidade["campus"],
            "papel_gestor": unidade["papel_gestor"],
            "titular_codigo": unidade["titular_codigo"],
            "headcount": unidade["headcount"],
            "alcance_ponderado_pct": round(alcance_pond, 2),
            "media_qualitativa": round(media_quali, 2) if pd.notna(media_quali) else np.nan,
            "fator_bruto": round(fator_bruto, 4),
            "fator_final": round(fator, 4),
            "travas_aplicadas": "; ".join(travas) if travas else "—",
            "bonus_alvo_sintetico": round(bonus_alvo, 2) if pd.notna(bonus_alvo) else np.nan,
            "bonus_calculado_sintetico": round(bonus, 2) if pd.notna(bonus) else np.nan,
            "status": status,
        })
    fechamento = pd.DataFrame(linhas)
    ordem = {"Empresa": 0, "Diretoria": 1, "Área": 2, "Gerência": 3,
             "Coordenação": 4}
    fechamento["_ordem"] = fechamento["nivel"].map(ordem)
    fechamento = (fechamento.sort_values(
        ["_ordem", "alcance_ponderado_pct"], ascending=[True, False])
        .drop(columns="_ordem").reset_index(drop=True))
    return por_meta, fechamento, alcance_empresa


def resumo_markdown(fechamento, por_meta, alcance_empresa):
    elegiveis = fechamento[fechamento["bonus_calculado_sintetico"].notna()]
    com_trava = elegiveis[elegiveis["travas_aplicadas"] != "—"]
    pendentes = fechamento[fechamento["status"] != "fechado"]
    por_campus = (elegiveis[elegiveis["campus"] != "Todos"]
                  .groupby("campus")["alcance_ponderado_pct"].mean()
                  .sort_values(ascending=False))
    linhas_campus = "\n".join(
        f"- {campus}: alcance ponderado médio de {valor:.1f}%"
        for campus, valor in por_campus.items())
    return f"""# Fechamento anual de metas e bônus — leitura executiva

Dados 100% sintéticos, gerados com semente fixa para o exercício da
empresa fictícia. Valores monetários são sintéticos.

## Resultado geral

- Alcance ponderado da empresa: {alcance_empresa:.1f}%.
- Unidades elegíveis a bônus: {len(elegiveis)}.
- Bônus total calculado: R$ {elegiveis['bonus_calculado_sintetico'].sum():,.2f}
  sobre alvo de R$ {elegiveis['bonus_alvo_sintetico'].sum():,.2f}.
- Fator final médio: {elegiveis['fator_final'].mean():.3f}.
- Unidades com alguma trava aplicada: {len(com_trava)}.
- Unidades pendentes por avaliação qualitativa incompleta: {len(pendentes)}.

## Alcance médio por campus

{linhas_campus}

## Leitura

O fechamento separa três coisas que costumam se misturar: alcance,
fator de pagamento e travas de governança. Alcance acima de 100% não
paga proporcionalmente sem limite, porque a curva tem teto; alcance
abaixo de 80% em uma meta não é compensado pelas demais naquela meta,
porque o piso zera o fator dela antes da ponderação. As travas atuam
depois da ponderação e ficam registradas unidade a unidade, de modo
que qualquer redução em relação ao fator bruto tem causa nomeada:
resultado corporativo, qualidade crítica ou avaliação qualitativa.
Avaliação qualitativa incompleta não reduz o bônus por estimativa;
retém o pagamento até a regularização, preservando a distinção entre
desempenho medido e processo incompleto.
"""


def main():
    consolidadas = pd.read_csv(RAIZ / "dados" / "metas_consolidadas.csv")
    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    por_meta, fechamento, alcance_empresa = fechar(consolidadas, estrutura)
    por_meta.to_csv(RAIZ / "dados" / "metas_com_alcance.csv", index=False)
    fechamento.to_csv(RAIZ / "dados" / "fechamento_bonus.csv", index=False)
    (RAIZ / "dados" / "resumo_fechamento.md").write_text(
        resumo_markdown(fechamento, por_meta, alcance_empresa),
        encoding="utf-8")
    elegiveis = fechamento[fechamento["bonus_calculado_sintetico"].notna()]
    print(f"alcance ponderado da empresa: {alcance_empresa:.1f}%")
    print(f"unidades fechadas: {len(fechamento)}; elegíveis a bônus: {len(elegiveis)}")
    print(f"bônus total calculado (sintético): "
          f"R$ {elegiveis['bonus_calculado_sintetico'].sum():,.2f}")
    print("arquivos em dados/: metas_com_alcance.csv, fechamento_bonus.csv, "
          "resumo_fechamento.md")


if __name__ == "__main__":
    main()
