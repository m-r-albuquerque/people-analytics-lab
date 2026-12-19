"""Fase 6 — painel de metas e bônus da empresa fictícia.

Mesmo padrão visual do painel da fase 3: tema escuro azul-marinho e
dourado, cartões de indicador, caixas de leitura executiva e números
em pt-BR. Lê as bases do fechamento produzidas pelo pipeline:

    python python/gerar_estrutura_metas.py
    python python/gerar_template.py --exemplo
    python python/importar_template.py template/template_metas_exemplo.xlsx \
        --resultados dados/resultados_automatizados.csv
    python python/motor_metas_bonus.py
    streamlit run python/painel_metas.py

Filtros por campus, área e nível atuam sobre todas as abas. Dados 100%
sintéticos; valores monetários são sintéticos.
"""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

RAIZ = Path(__file__).resolve().parent.parent

NAVY = "#0B1220"
NAVY_CARD = "#111C30"
NAVY_LINE = "#3A4F75"
GOLD = "#C9A227"
GOLD_SOFT = "#EBCB7A"
TEAL = "#35B5A5"
STEEL = "#7FA0C4"
TEXT = "#F2F5FA"
MUTED = "#C3CEDF"
VERMELHO = "#E57373"

st.set_page_config(page_title="People Analytics Lab — metas e bônus",
                   layout="wide", initial_sidebar_state="expanded")
st.markdown(
    f"""
    <style>
      .stApp {{ background: {NAVY}; color: {TEXT}; }}
      [data-testid="stSidebar"] {{ background: #0D1728;
          border-right: 1px solid {NAVY_LINE}; }}
      h1, h2, h3 {{ color: {TEXT}; letter-spacing: .2px; }}
      [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
      .stCaption, small {{ color: {MUTED} !important; }}
      [data-testid="stMarkdownContainer"] p {{ color: {TEXT}; }}
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
          color: {MUTED} !important; }}
      [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label,
      .stSelectbox label p, .stMultiSelect label p {{ color: {TEXT} !important; }}
      [data-baseweb="select"] > div {{ background: {NAVY_CARD};
          border-color: {NAVY_LINE}; color: {TEXT}; }}
      [data-baseweb="select"] span, [data-baseweb="select"] input {{
          color: {TEXT}; }}
      [data-baseweb="tag"] {{ background: #1E3355; color: {TEXT}; }}
      hr {{ border-color: {NAVY_LINE}; }}
      .kpi-row {{ display: grid;
          grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
          gap: 14px; margin: 6px 0 18px 0; }}
      .kpi {{ background: {NAVY_CARD}; border: 1px solid {NAVY_LINE};
          border-top: 3px solid {GOLD}; border-radius: 10px;
          padding: 16px 18px; }}
      .kpi.teal {{ border-top-color: {TEAL}; }}
      .kpi .rotulo {{ color: {MUTED}; font-size: .78rem;
          text-transform: uppercase; letter-spacing: .08em;
          margin-bottom: 6px; }}
      .kpi .valor {{ color: {TEXT}; font-size: 1.9rem; font-weight: 700;
          line-height: 1.1; }}
      .kpi .valor em {{ color: {GOLD_SOFT}; font-style: normal; }}
      .kpi .nota {{ color: {MUTED}; font-size: .82rem; margin-top: 6px; }}
      .leitura {{ background: {NAVY_CARD}; border: 1px solid {NAVY_LINE};
          border-left: 4px solid {GOLD}; border-radius: 8px;
          padding: 14px 18px; margin: 10px 0 18px 0; color: {TEXT}; }}
    </style>
    """, unsafe_allow_html=True)


def fmt_pct(valor, casas=1):
    return f"{valor:.{casas}f}%".replace(".", ",")


def fmt_moeda(valor):
    return ("R$ " + f"{valor:,.0f}".replace(",", "X").replace(".", ",")
            .replace("X", "."))


def layout(fig, titulo, altura=380):
    fig.update_layout(
        title=dict(text=titulo, font=dict(color=TEXT, size=16)),
        paper_bgcolor=NAVY, plot_bgcolor=NAVY, height=altura,
        font=dict(color=MUTED), margin=dict(l=50, r=30, t=60, b=60),
        legend=dict(font=dict(color=MUTED)))
    fig.update_xaxes(gridcolor=NAVY_LINE, zerolinecolor=NAVY_LINE,
                     tickfont=dict(color=MUTED))
    fig.update_yaxes(gridcolor=NAVY_LINE, zerolinecolor=NAVY_LINE,
                     tickfont=dict(color=MUTED))
    return fig


@st.cache_data
def carregar():
    fechamento = pd.read_csv(RAIZ / "dados" / "fechamento_bonus.csv")
    metas = pd.read_csv(RAIZ / "dados" / "metas_com_alcance.csv")
    return fechamento, metas


def main():
    st.title("Empresa fictícia — metas e bônus")
    st.caption("Fase 6 · cascata de metas, fechamento anual e travas de "
               "governança · dados 100% sintéticos")
    try:
        fechamento, metas = carregar()
    except FileNotFoundError:
        st.error("Bases do fechamento não encontradas. Rodar o pipeline da "
                 "fase 6 antes do painel: gerar_estrutura_metas.py, "
                 "gerar_template.py, importar_template.py e "
                 "motor_metas_bonus.py.")
        return

    elegiveis = fechamento[fechamento["bonus_calculado_sintetico"].notna()]
    with st.sidebar:
        st.header("Filtros")
        campi = st.multiselect("Campus", sorted(
            c for c in elegiveis["campus"].unique() if c != "Todos"),
            default=sorted(c for c in elegiveis["campus"].unique()
                           if c != "Todos"))
        areas = st.multiselect("Área", sorted(
            a for a in elegiveis["area"].unique() if a != "—"),
            default=sorted(a for a in elegiveis["area"].unique() if a != "—"))
        niveis = st.multiselect("Nível", ["Diretoria", "Área", "Gerência",
                                          "Coordenação"],
                                default=["Diretoria", "Área", "Gerência",
                                         "Coordenação"])
        st.caption("Unidades de diretoria e área consolidam todos os campi; "
                   "o filtro de campus atua sobre gerências e coordenações.")
        st.caption("Método: alcance com teto de 130%, piso de pagamento em "
                   "80%, fator ponderado pelos pesos e travas corporativa, "
                   "de qualidade e qualitativa registradas por unidade.")

    mascara = (elegiveis["nivel"].isin(niveis)
               & ((elegiveis["campus"].isin(campi))
                  | (elegiveis["campus"] == "Todos"))
               & ((elegiveis["area"].isin(areas))
                  | (elegiveis["area"] == "—")))
    base = elegiveis[mascara]
    metas_base = metas[metas["unidade_id"].isin(base["unidade_id"])]
    if base.empty:
        st.warning("Nenhuma unidade no recorte selecionado.")
        return

    empresa = fechamento[fechamento["unidade_id"] == "EMP"].iloc[0]
    com_trava = base[base["travas_aplicadas"] != "—"]
    kpis = [
        ("Alcance da empresa", fmt_pct(empresa["alcance_ponderado_pct"]),
         "ponderado, teto de 130% por meta", ""),
        ("Alcance médio do recorte",
         fmt_pct(base["alcance_ponderado_pct"].mean()),
         f"{len(base)} unidades elegíveis", ""),
        ("Metas acima de 100%",
         fmt_pct((metas_base["alcance_pct"] >= 100).mean() * 100),
         "sobre metas e itens do recorte", "teal"),
        ("Bônus calculado", fmt_moeda(base["bonus_calculado_sintetico"].sum()),
         f"alvo de {fmt_moeda(base['bonus_alvo_sintetico'].sum())}", ""),
        ("Unidades com trava", str(len(com_trava)),
         "causa registrada por unidade", "teal"),
    ]
    st.markdown('<div class="kpi-row">' + "".join(
        f'<div class="kpi {classe}"><div class="rotulo">{rotulo}</div>'
        f'<div class="valor"><em>{valor}</em></div>'
        f'<div class="nota">{nota}</div></div>'
        for rotulo, valor, nota, classe in kpis) + "</div>",
        unsafe_allow_html=True)

    aba_geral, aba_metas, aba_ranking, aba_bonus, aba_quali = st.tabs([
        "Visão geral", "Alcance por meta", "Ranking", "Bônus e travas",
        "Itens qualitativos"])

    with aba_geral:
        por_campus = (base[base["campus"] != "Todos"]
                      .groupby("campus")["alcance_ponderado_pct"].mean()
                      .sort_values())
        fig = go.Figure(go.Bar(
            x=por_campus.values, y=por_campus.index, orientation="h",
            marker_color=[GOLD if v == por_campus.max() else STEEL
                          for v in por_campus.values],
            text=[fmt_pct(v) for v in por_campus.values],
            textposition="outside"))
        fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
        st.plotly_chart(layout(fig, "Alcance ponderado médio por campus"),
                        use_container_width=True)
        por_area = (base[base["area"] != "—"]
                    .groupby("area")["alcance_ponderado_pct"].mean()
                    .sort_values())
        fig = go.Figure(go.Bar(
            x=por_area.values, y=por_area.index, orientation="h",
            marker_color=STEEL,
            text=[fmt_pct(v) for v in por_area.values],
            textposition="outside"))
        fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
        st.plotly_chart(layout(fig, "Alcance ponderado médio por área"),
                        use_container_width=True)
        melhor = por_campus.idxmax() if len(por_campus) else "—"
        pior = por_campus.idxmin() if len(por_campus) else "—"
        st.markdown(
            f'<div class="leitura"><b>Leitura executiva.</b> O alcance da '
            f'empresa fechou em {fmt_pct(empresa["alcance_ponderado_pct"])}. '
            f'No recorte, {melhor} lidera o alcance médio por campus e '
            f'{pior} fecha a lista, coerente com a pressão de turnover '
            f'precoce e absenteísmo já observada nas fases de coortes e '
            f'scoring. Alcance, fator de pagamento e travas são grandezas '
            f'distintas: a curva tem piso e teto, e cada redução por trava '
            f'tem causa nomeada na aba de bônus.</div>',
            unsafe_allow_html=True)

    with aba_metas:
        resumo = (metas_base.groupby(["meta_id", "meta_nome", "tipo"])
                  ["alcance_pct"].agg(["mean", "count"]).reset_index()
                  .sort_values("mean"))
        fig = go.Figure(go.Bar(
            x=resumo["mean"], y=resumo["meta_nome"], orientation="h",
            marker_color=[TEAL if t == "qualitativa" else GOLD
                          for t in resumo["tipo"]],
            text=[fmt_pct(v) for v in resumo["mean"]],
            textposition="outside"))
        fig.add_vline(x=100, line_dash="dash", line_color=STEEL)
        fig.add_vline(x=80, line_dash="dot", line_color=VERMELHO)
        st.plotly_chart(layout(
            fig, "Alcance médio por meta (dourado: quantitativa; "
                 "verde-azulado: qualitativa)", altura=520),
            use_container_width=True)
        st.caption("Linha tracejada em 100% é a meta; linha pontilhada em "
                   "80% é o piso de pagamento por meta.")
        st.dataframe(resumo.rename(columns={
            "meta_id": "Código", "meta_nome": "Meta", "tipo": "Tipo",
            "mean": "Alcance médio (%)", "count": "Unidades"}),
            use_container_width=True, hide_index=True)

    with aba_ranking:
        ranking = base.sort_values("alcance_ponderado_pct", ascending=False)
        topo = ranking.head(15).iloc[::-1]
        fig = go.Figure(go.Bar(
            x=topo["alcance_ponderado_pct"], y=topo["unidade"],
            orientation="h", marker_color=GOLD,
            text=[fmt_pct(v) for v in topo["alcance_ponderado_pct"]],
            textposition="outside"))
        fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
        st.plotly_chart(layout(fig, "Ranking de alcance ponderado — 15 "
                                    "primeiras unidades", altura=520),
                        use_container_width=True)
        st.dataframe(ranking[["unidade", "nivel", "area", "campus",
                              "alcance_ponderado_pct", "media_qualitativa",
                              "fator_final", "travas_aplicadas"]].rename(
            columns={"unidade": "Unidade", "nivel": "Nível", "area": "Área",
                     "campus": "Campus",
                     "alcance_ponderado_pct": "Alcance ponderado (%)",
                     "media_qualitativa": "Média qualitativa",
                     "fator_final": "Fator final",
                     "travas_aplicadas": "Travas"}),
            use_container_width=True, hide_index=True)

    with aba_bonus:
        por_nivel = (base.groupby("nivel")[
            ["bonus_alvo_sintetico", "bonus_calculado_sintetico"]].sum()
            .reindex(["Diretoria", "Área", "Gerência", "Coordenação"])
            .dropna(how="all"))
        fig = go.Figure()
        fig.add_bar(x=por_nivel.index, y=por_nivel["bonus_alvo_sintetico"],
                    name="Alvo", marker_color=STEEL)
        fig.add_bar(x=por_nivel.index,
                    y=por_nivel["bonus_calculado_sintetico"],
                    name="Calculado", marker_color=GOLD)
        st.plotly_chart(layout(fig, "Bônus alvo e calculado por nível "
                                    "(valores sintéticos)"),
                        use_container_width=True)
        st.subheader("Unidades com trava aplicada")
        if com_trava.empty:
            st.caption("Nenhuma trava no recorte selecionado.")
        else:
            st.dataframe(com_trava[["unidade", "nivel", "area", "campus",
                                    "fator_bruto", "fator_final",
                                    "travas_aplicadas"]].rename(columns={
                "unidade": "Unidade", "nivel": "Nível", "area": "Área",
                "campus": "Campus", "fator_bruto": "Fator bruto",
                "fator_final": "Fator final", "travas_aplicadas": "Trava"}),
                use_container_width=True, hide_index=True)
        st.download_button(
            "Baixar fechamento do recorte (CSV)",
            base.to_csv(index=False).encode("utf-8"),
            file_name="fechamento_bonus_recorte.csv", mime="text/csv")

    with aba_quali:
        quali = metas_base[metas_base["tipo"] == "qualitativa"]
        distribuicao = (quali["nota_qualitativa"].value_counts()
                        .reindex([1, 2, 3, 4, 5], fill_value=0))
        fig = go.Figure(go.Bar(
            x=[str(int(n)) for n in distribuicao.index],
            y=distribuicao.values,
            marker_color=[VERMELHO, VERMELHO, STEEL, TEAL, GOLD],
            text=distribuicao.values, textposition="outside"))
        st.plotly_chart(layout(fig, "Distribuição das notas qualitativas "
                                    "(1 a 5, preenchimento manual)"),
                        use_container_width=True)
        por_item = (quali.groupby("meta_nome")["nota_qualitativa"].mean()
                    .sort_values())
        fig = go.Figure(go.Bar(
            x=por_item.values, y=por_item.index, orientation="h",
            marker_color=TEAL,
            text=[f"{v:.2f}".replace(".", ",") for v in por_item.values],
            textposition="outside"))
        fig.add_vline(x=3, line_dash="dot", line_color=VERMELHO)
        st.plotly_chart(layout(fig, "Nota média por item qualitativo"),
                        use_container_width=True)
        st.caption("Linha pontilhada em 3,0: média qualitativa da unidade "
                   "abaixo desse valor reduz o fator à metade; avaliação "
                   "incompleta retém o bônus até a regularização.")


if __name__ == "__main__":
    main()
