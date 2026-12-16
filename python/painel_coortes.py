"""Fase 3 — painel completo: listening e coortes da empresa fictícia.

Alternativa leve ao Power BI Desktop: Streamlit + Plotly lendo os CSVs
das fases 1 e 2, com as mesmas medidas documentadas em powerbi/medidas.dax.

Rodar (da raiz do projeto):
    pip install streamlit plotly pandas
    streamlit run python/painel_coortes.py

Método (o mesmo da fase 2):
- Censura à direita: para cada horizonte (30/60/90/180 dias), só entram
  admissões com janela completa de observação até 31/12/2025. Sem isso,
  as safras recentes pareceriam reter mais só por não terem tido tempo
  de sair.
- Curvas de Kaplan-Meier: quem não saiu entra como censurado no tempo
  observado.
- Listening: médias por bloco com margem de erro de 95%
  (1,96 x desvio-padrão / raiz de n) e percentual favorável (notas 4-5).
- Dados 100% sintéticos, com efeitos plantados no gerador.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

RAIZ = Path(__file__).resolve().parent.parent
FIM_JANELA = pd.Timestamp("2025-12-31")
HORIZONTES = [30, 60, 90, 180]

# ---------------------------------------------------------------- tema
NAVY = "#0B1220"        # fundo
NAVY_CARD = "#111C30"   # cartões
NAVY_LINE = "#3A4F75"   # bordas/grade (claro o bastante p/ enxergar no fundo)
GOLD = "#C9A227"        # acento principal
GOLD_SOFT = "#EBCB7A"
TEAL = "#35B5A5"        # acento secundário
STEEL = "#7FA0C4"       # barras neutras
TEXT = "#F2F5FA"
# texto secundário: #C3CEDF sobre o fundo = contraste ~11,8:1 (WCAG AAA);
# o anterior (#9AA8BF) lia escuro demais em rótulos pequenos
MUTED = "#C3CEDF"

ORDEM_CAMPUS = ["Natal", "São Paulo", "Curitiba", "Belo Horizonte"]
ORDEM_MODO = ["Presencial", "Híbrido", "Remoto"]
CORES_MODO = {"Presencial": GOLD, "Híbrido": STEEL, "Remoto": TEAL}
CORES_CAMPUS = {
    "Natal": GOLD,
    "São Paulo": STEEL,
    "Curitiba": "#9DBBDE",
    "Belo Horizonte": TEAL,
}
BLOCOS = {
    "nota_lideranca": "Liderança",
    "nota_reconhecimento": "Reconhecimento",
    "nota_desenvolvimento": "Desenvolvimento",
    "nota_bem_estar": "Bem-estar",
    "nota_pertencimento": "Pertencimento",
}

st.set_page_config(
    page_title="People Analytics Lab — listening e coortes",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    f"""
    <style>
      .stApp {{ background: {NAVY}; color: {TEXT}; }}
      [data-testid="stSidebar"] {{ background: #0D1728; border-right: 1px solid {NAVY_LINE}; }}
      h1, h2, h3 {{ color: {TEXT}; letter-spacing: .2px; }}
      /* textos de apoio: o tema padrão do Streamlit é claro e escurece
         captions/rótulos sobre o fundo escuro — forçar cores claras */
      [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
      .stCaption, small {{ color: {MUTED} !important; }}
      [data-testid="stMarkdownContainer"] p {{ color: {TEXT}; }}
      [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
      [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{ color: {MUTED} !important; }}
      [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label,
      .stRadio label p, .stSelectbox label p, .stMultiSelect label p {{ color: {TEXT} !important; }}
      .stRadio [role="radiogroup"] label p {{ color: {MUTED} !important; }}
      [data-baseweb="select"] > div {{ background: {NAVY_CARD}; border-color: {NAVY_LINE};
                                        color: {TEXT}; }}
      [data-baseweb="select"] span, [data-baseweb="select"] input {{ color: {TEXT}; }}
      [data-baseweb="tag"] {{ background: #1E3355; color: {TEXT}; }}
      hr {{ border-color: {NAVY_LINE}; }}
      .kpi-row {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
                  gap: 14px; margin: 6px 0 18px 0; }}
      .kpi {{ background: {NAVY_CARD}; border: 1px solid {NAVY_LINE};
              border-top: 3px solid {GOLD}; border-radius: 10px; padding: 16px 18px; }}
      .kpi.teal {{ border-top-color: {TEAL}; }}
      .kpi .rotulo {{ color: {MUTED}; font-size: .78rem; text-transform: uppercase;
                      letter-spacing: .08em; margin-bottom: 6px; }}
      .kpi .valor {{ color: {TEXT}; font-size: 1.9rem; font-weight: 700; line-height: 1.1; }}
      .kpi .valor em {{ color: {GOLD_SOFT}; font-style: normal; }}
      .kpi .nota {{ color: {MUTED}; font-size: .82rem; margin-top: 6px; }}
      .leitura {{ background: {NAVY_CARD}; border: 1px solid {NAVY_LINE};
                  border-left: 4px solid {GOLD}; border-radius: 8px;
                  padding: 14px 18px; margin: 10px 0 18px 0; color: {TEXT}; }}
      .leitura b {{ color: {GOLD_SOFT}; }}
      .stTabs [data-baseweb="tab-list"] {{ gap: 6px; border-bottom: 1px solid {NAVY_LINE}; }}
      .stTabs [data-baseweb="tab"] {{ color: {MUTED}; font-weight: 600; }}
      /* o texto da aba vive num <p> interno que o tema padrão escurece */
      .stTabs [data-baseweb="tab"] p, .stTabs [data-baseweb="tab"] div {{ color: {MUTED} !important; }}
      .stTabs [data-baseweb="tab"]:hover p {{ color: {TEXT} !important; }}
      .stTabs [aria-selected="true"] {{ color: {GOLD_SOFT}; }}
      .stTabs [aria-selected="true"] p, .stTabs [aria-selected="true"] div {{ color: {GOLD_SOFT} !important; }}
      .stTabs [data-baseweb="tab-highlight"] {{ background: {GOLD}; }}
      .stTabs [data-baseweb="tab-border"] {{ background: {NAVY_LINE}; }}
    </style>
    """,
    unsafe_allow_html=True,
)


def fmt(x: float, casas: int = 1) -> str:
    """Número no padrão pt-BR: 28,6."""
    return f"{x:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def fmt_int(x: float) -> str:
    return f"{int(round(x)):,}".replace(",", ".")


# ---------------------------------------------------------------- dados
@st.cache_data
def carregar_admissoes() -> pd.DataFrame:
    adm = pd.read_csv(
        RAIZ / "dados" / "admissoes.csv",
        parse_dates=["data_admissao", "data_desligamento"],
    )
    adm["dias_ate_saida"] = (adm["data_desligamento"] - adm["data_admissao"]).dt.days
    adm["saiu"] = adm["data_desligamento"].notna()
    # tempo observado: até a saída ou até o fim da janela (censura)
    adm["tempo_observado"] = (
        adm["data_desligamento"].fillna(FIM_JANELA) - adm["data_admissao"]
    ).dt.days
    for h in HORIZONTES:
        adm[f"janela_completa_{h}"] = adm["data_admissao"] <= FIM_JANELA - pd.Timedelta(days=h)
        adm[f"saiu_{h}"] = adm["dias_ate_saida"] <= h
    adm["safra"] = adm["data_admissao"].dt.to_period("M").dt.to_timestamp()
    adm["faixa_salario"] = pd.cut(
        adm["salario_entrada"],
        bins=[0, 1900, np.inf],
        labels=["Até R$ 1.900", "Acima de R$ 1.900"],
    )
    return adm


@st.cache_data
def carregar_respondentes() -> pd.DataFrame:
    resp = pd.read_csv(RAIZ / "dados" / "respondentes.csv")
    resp = resp.rename(
        columns={"nota_liderança": "nota_lideranca", "nota_bem-estar": "nota_bem_estar"}
    )
    # fase 1 gravou o modo em minúsculas; fase 2, capitalizado — conformar
    resp["modo_trabalho"] = resp["modo_trabalho"].str.strip().str.capitalize()
    resp["nota_geral"] = resp[list(BLOCOS)].mean(axis=1)
    return resp


adm = carregar_admissoes()
resp = carregar_respondentes()

# ---------------------------------------------------------------- filtros
with st.sidebar:
    st.markdown("## People Analytics Lab")
    st.caption(
        "Empresa fictícia, dados sintéticos. Listening (fase 1) e coortes "
        "de admissão (fase 2) no mesmo painel (fase 3)."
    )
    st.markdown("### Filtros")
    campi_sel = st.multiselect("Campus", ORDEM_CAMPUS, default=ORDEM_CAMPUS)
    modos_sel = st.multiselect("Modo de trabalho", ORDEM_MODO, default=ORDEM_MODO)
    st.markdown("### Método")
    st.caption(
        "Censura à direita: cada horizonte só inclui admissões com janela "
        "completa até 31/12/2025. Kaplan-Meier censura quem não saiu. "
        "Listening com margem de erro de 95%."
    )

if not campi_sel or not modos_sel:
    st.warning("Selecione ao menos um campus e um modo de trabalho na barra lateral.")
    st.stop()

adm_f = adm[adm["campus"].isin(campi_sel) & adm["modo_trabalho"].isin(modos_sel)]
resp_f = resp[resp["campus"].isin(campi_sel) & resp["modo_trabalho"].isin(modos_sel)]
filtrado = len(campi_sel) < len(ORDEM_CAMPUS) or len(modos_sel) < len(ORDEM_MODO)


# ---------------------------------------------------------------- cálculos
def taxa_saida(df: pd.DataFrame, horizonte: int = 90) -> float:
    base = df[df[f"janela_completa_{horizonte}"]]
    return 100 * base[f"saiu_{horizonte}"].mean() if len(base) else np.nan


def tabela_saida(df: pd.DataFrame, coluna: str, ordem: list | None = None) -> pd.DataFrame:
    """Saída até 90 dias por grupo, com base, IC 95% e ordem fixa."""
    base = df[df["janela_completa_90"]]
    g = base.groupby(coluna, observed=True).agg(
        base_90=("saiu_90", "size"), saidas_90=("saiu_90", "sum"), taxa=("saiu_90", "mean")
    )
    g["taxa_pct"] = 100 * g["taxa"]
    # IC 95% da proporção (aproximação normal)
    g["ic95"] = 100 * 1.96 * np.sqrt(g["taxa"] * (1 - g["taxa"]) / g["base_90"])
    if ordem:
        g = g.reindex([o for o in ordem if o in g.index])
    return g.reset_index()


def kaplan_meier(df: pd.DataFrame) -> pd.DataFrame:
    """Curva de sobrevivência: S(t) com censura de quem não saiu."""
    tempos = np.sort(df.loc[df["saiu"], "tempo_observado"].unique())
    tempos = tempos[tempos >= 0]
    s, linhas = 1.0, [{"dia": 0, "sobrevivencia": 100.0}]
    for t in tempos:
        em_risco = (df["tempo_observado"] >= t).sum()
        eventos = ((df["tempo_observado"] == t) & df["saiu"]).sum()
        if em_risco:
            s *= 1 - eventos / em_risco
        linhas.append({"dia": int(t), "sobrevivencia": 100 * s})
    return pd.DataFrame(linhas)


def sobrevivencia_em(curva: pd.DataFrame, dia: int) -> float:
    ate = curva[curva["dia"] <= dia]
    return float(ate["sobrevivencia"].iloc[-1]) if len(ate) else 100.0


def listening_por_campus(df: pd.DataFrame) -> pd.DataFrame:
    linhas = []
    for campus, g in df.groupby("campus"):
        linha = {"campus": campus, "respondentes": len(g)}
        for col in list(BLOCOS) + ["nota_geral"]:
            linha[col] = g[col].mean()
            linha[f"me_{col}"] = 1.96 * g[col].std(ddof=1) / np.sqrt(len(g))
        fav = (g[list(BLOCOS)] >= 4).mean().mean()
        linha["favoravel_pct"] = 100 * fav
        linha["me_favoravel"] = 100 * 1.96 * np.sqrt(fav * (1 - fav) / len(g))
        linhas.append(linha)
    out = pd.DataFrame(linhas).set_index("campus")
    return out.reindex([c for c in ORDEM_CAMPUS if c in out.index]).reset_index()


def layout(fig: go.Figure, titulo: str, eixo_y: str, altura: int = 380) -> go.Figure:
    fig.update_layout(
        title=dict(text=titulo, font=dict(size=16, color=TEXT)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=TEXT, family="sans-serif", size=13),
        height=altura,
        margin=dict(l=50, r=30, t=55, b=45),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0,
                    font=dict(color=TEXT, size=13)),
        hovermode="closest",
        hoverlabel=dict(bgcolor=NAVY_CARD, bordercolor=NAVY_LINE,
                        font=dict(color=TEXT, size=13)),
    )
    # tickfont/title_font explícitos: sem isso o Plotly usa cinza escuro
    # do template padrão nos rótulos de eixo sobre o fundo azul-marinho
    eixos = dict(
        gridcolor=NAVY_LINE, zerolinecolor=NAVY_LINE, linecolor=NAVY_LINE,
        tickfont=dict(color=MUTED, size=12),
        title_font=dict(color=TEXT, size=13),
    )
    fig.update_xaxes(**eixos)
    fig.update_yaxes(title=eixo_y, **eixos)
    return fig


def grafico_barras(tab: pd.DataFrame, coluna: str, cores: dict, titulo: str) -> go.Figure:
    fig = go.Figure(
        go.Bar(
            x=tab[coluna],
            y=tab["taxa_pct"],
            marker_color=[cores.get(v, STEEL) for v in tab[coluna]],
            error_y=dict(type="data", array=tab["ic95"], color=MUTED, thickness=1.2),
            text=[f"{fmt(v)}%" for v in tab["taxa_pct"]],
            textposition="outside",
            textfont=dict(color=TEXT, size=14),
            hovertemplate=(
                "%{x}<br>Saída até 90 dias: %{y:.1f}%"
                "<br>Base (janela completa): %{customdata[0]}"
                "<br>Saídas: %{customdata[1]}<extra></extra>"
            ),
            customdata=tab[["base_90", "saidas_90"]].values,
        )
    )
    teto = (tab["taxa_pct"] + tab["ic95"]).max() * 1.18
    fig.update_yaxes(range=[0, teto], ticksuffix="%")
    return layout(fig, titulo, "Saída até 90 dias (%)")


# ---------------------------------------------------------------- cabeçalho
st.title("Empresa fictícia — listening e coortes")
st.caption(
    "8.000 admissões sintéticas (2023–2025) e 6.000 respondentes de clima. "
    "Mesma empresa, mesmos campi e modos de trabalho nas duas frentes."
    + ("  **Filtros ativos** — números abaixo refletem a seleção." if filtrado else "")
)

tab_geral, tab_saida, tab_sobrev, tab_listening, tab_cruz = st.tabs(
    ["Visão geral", "Saída até 90 dias", "Sobrevivência", "Listening", "Listening × coortes"]
)

# ================================================================ visão geral
with tab_geral:
    saida90 = taxa_saida(adm_f)
    por_modo = tabela_saida(adm_f, "modo_trabalho", ORDEM_MODO)
    taxa_modo = dict(zip(por_modo["modo_trabalho"], por_modo["taxa_pct"]))
    gap = taxa_modo.get("Presencial", np.nan) - taxa_modo.get("Remoto", np.nan)

    st.markdown(
        f"""
        <div class="kpi-row">
          <div class="kpi"><div class="rotulo">Admissões</div>
            <div class="valor">{fmt_int(len(adm_f))}</div>
            <div class="nota">safras de jan/2023 a dez/2025</div></div>
          <div class="kpi"><div class="rotulo">Retenção em 90 dias</div>
            <div class="valor"><em>{fmt(100 - saida90)}%</em></div>
            <div class="nota">base com janela completa</div></div>
          <div class="kpi"><div class="rotulo">Saída até 90 dias</div>
            <div class="valor">{fmt(saida90)}%</div>
            <div class="nota">o gargalo da experiência de entrada</div></div>
          <div class="kpi teal"><div class="rotulo">Presencial − remoto</div>
            <div class="valor"><em>+{fmt(gap)} p.p.</em></div>
            <div class="nota">maior divisor da saída precoce</div></div>
          <div class="kpi teal"><div class="rotulo">Respondentes de clima</div>
            <div class="valor">{fmt_int(len(resp_f))}</div>
            <div class="nota">média geral {fmt(resp_f['nota_geral'].mean(), 2)} de 5</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        ret = []
        for h in HORIZONTES:
            base = adm_f[adm_f[f"janela_completa_{h}"]]
            ret.append({"horizonte": f"{h} dias", "retencao": 100 * (1 - base[f"saiu_{h}"].mean())})
        ret = pd.DataFrame(ret)
        fig = go.Figure(
            go.Bar(
                x=ret["horizonte"], y=ret["retencao"],
                marker_color=[GOLD if h == "90 dias" else STEEL for h in ret["horizonte"]],
                text=[f"{fmt(v)}%" for v in ret["retencao"]],
                textposition="outside", textfont=dict(color=TEXT, size=14),
                hovertemplate="%{x}: %{y:.1f}% retidos<extra></extra>",
            )
        )
        fig.update_yaxes(range=[0, 112], ticksuffix="%")
        st.plotly_chart(layout(fig, "Retenção por horizonte", "Retidos (%)"),
                        use_container_width=True)
    with col2:
        st.plotly_chart(
            grafico_barras(por_modo, "modo_trabalho", CORES_MODO,
                           "Saída até 90 dias por modo de trabalho"),
            use_container_width=True,
        )

    st.markdown(
        """
        <div class="leitura"><b>Leitura.</b> A saída precoce não é difusa:
        concentra-se no presencial, no campus de Natal e na faixa salarial
        de entrada mais baixa. Antes de contratar mais, vale atacar a
        primeira experiência onde ela é mais frágil — é a mesma história
        que o listening conta pelo lado da percepção.</div>
        """,
        unsafe_allow_html=True,
    )

# ================================================================ saída 90 dias
with tab_saida:
    por_campus = tabela_saida(adm_f, "campus", ORDEM_CAMPUS)
    por_faixa = tabela_saida(adm_f, "faixa_salario", ["Até R$ 1.900", "Acima de R$ 1.900"])
    cores_faixa = {"Até R$ 1.900": GOLD, "Acima de R$ 1.900": TEAL}

    col1, col2, col3 = st.columns(3)
    with col1:
        st.plotly_chart(grafico_barras(por_modo, "modo_trabalho", CORES_MODO,
                                       "Por modo de trabalho"),
                        use_container_width=True)
    with col2:
        st.plotly_chart(grafico_barras(por_campus, "campus", CORES_CAMPUS, "Por campus"),
                        use_container_width=True)
    with col3:
        st.plotly_chart(grafico_barras(por_faixa, "faixa_salario", cores_faixa,
                                       "Por salário de entrada"),
                        use_container_width=True)
    st.caption("Barras de erro: IC 95% da proporção. Base restrita a admissões "
               "com janela completa de 90 dias (censura tratada).")

    # evolução por safra mensal
    base90 = adm_f[adm_f["janela_completa_90"]]
    safra = (
        base90.groupby("safra")
        .agg(base=("saiu_90", "size"), taxa=("saiu_90", "mean"))
        .reset_index()
    )
    safra["taxa_pct"] = 100 * safra["taxa"]
    safra["media_movel"] = safra["taxa_pct"].rolling(3, center=True).mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=safra["safra"], y=safra["taxa_pct"], mode="markers",
        name="Safra mensal", marker=dict(color=STEEL, size=7),
        hovertemplate="%{x|%b/%Y}<br>Saída 90 dias: %{y:.1f}%<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=safra["safra"], y=safra["media_movel"], mode="lines",
        name="Média móvel (3 safras)", line=dict(color=GOLD, width=3),
        hovertemplate="%{x|%b/%Y}<br>Média móvel: %{y:.1f}%<extra></extra>",
    ))
    fig.update_yaxes(ticksuffix="%")
    st.plotly_chart(layout(fig, "Saída até 90 dias por safra de admissão",
                           "Saída até 90 dias (%)"),
                    use_container_width=True)

    detalhe = por_campus.copy()
    detalhe["Saída até 90 dias"] = detalhe["taxa_pct"].map(lambda v: f"{fmt(v)}%")
    detalhe["IC 95% (± p.p.)"] = detalhe["ic95"].map(lambda v: fmt(v))
    st.dataframe(
        detalhe.rename(columns={"campus": "Campus", "base_90": "Base (janela completa)",
                                "saidas_90": "Saídas até 90 dias"})
        [["Campus", "Base (janela completa)", "Saídas até 90 dias",
          "Saída até 90 dias", "IC 95% (± p.p.)"]],
        use_container_width=True, hide_index=True,
    )

# ================================================================ sobrevivência
with tab_sobrev:
    recorte = st.radio("Curvas por", ["Modo de trabalho", "Campus"], horizontal=True)
    coluna = "modo_trabalho" if recorte == "Modo de trabalho" else "campus"
    ordem = ORDEM_MODO if coluna == "modo_trabalho" else ORDEM_CAMPUS
    cores = CORES_MODO if coluna == "modo_trabalho" else CORES_CAMPUS

    fig = go.Figure()
    linhas_tabela = []
    for grupo in ordem:
        sub = adm_f[adm_f[coluna] == grupo]
        if sub.empty:
            continue
        curva = kaplan_meier(sub)
        curva = curva[curva["dia"] <= 730]
        fig.add_trace(go.Scatter(
            x=curva["dia"], y=curva["sobrevivencia"], mode="lines",
            name=grupo, line=dict(color=cores.get(grupo, STEEL), width=3, shape="hv"),
            hovertemplate=f"{grupo}<br>Dia %{{x}}: %{{y:.1f}}% retidos<extra></extra>",
        ))
        linhas_tabela.append({
            recorte: grupo,
            **{f"S({d}d)": f"{fmt(sobrevivencia_em(curva, d))}%" for d in [30, 60, 90, 180, 365]},
        })
    fig.add_vline(x=90, line=dict(color=MUTED, dash="dot"))
    fig.add_annotation(x=90, y=102, text="90 dias", showarrow=False, font=dict(color=MUTED))
    fig.update_yaxes(range=[55, 104], ticksuffix="%")
    fig.update_xaxes(title="Dias desde a admissão")
    st.plotly_chart(layout(fig, f"Kaplan-Meier — retenção por {recorte.lower()}",
                           "Retidos (%)", altura=460),
                    use_container_width=True)
    st.dataframe(pd.DataFrame(linhas_tabela), use_container_width=True, hide_index=True)
    st.caption("Quem não saiu entra como censurado no tempo observado até "
               "31/12/2025 — a curva não pune nem premia safras recentes.")

# ================================================================ listening
with tab_listening:
    lis = listening_por_campus(resp_f)

    # médias por bloco (heatmap campus x bloco)
    matriz = lis.set_index("campus")[list(BLOCOS)]
    matriz.columns = [BLOCOS[c] for c in matriz.columns]
    fig = go.Figure(go.Heatmap(
        z=matriz.values, x=list(matriz.columns), y=list(matriz.index),
        # escala escura o bastante p/ o texto claro das células ler bem
        colorscale=[[0, "#1B2C47"], [0.55, "#46648C"], [1, "#8A6D1F"]],
        zmin=3.4, zmax=4.0,
        text=[[fmt(v, 2) for v in linha] for linha in matriz.values],
        texttemplate="%{text}", textfont=dict(color=TEXT, size=13),
        colorbar=dict(title=dict(text="Média", font=dict(color=TEXT)),
                      tickfont=dict(color=MUTED), outlinecolor=NAVY_LINE),
        hovertemplate="%{y} · %{x}: %{z:.2f}<extra></extra>",
    ))
    st.plotly_chart(layout(fig, "Médias por bloco e campus (escala 1–5)", "",
                           altura=340),
                    use_container_width=True)

    col1, col2 = st.columns(2)
    with col1:
        fig = go.Figure()
        for col, nome, cor in [("nota_bem_estar", "Bem-estar", GOLD),
                               ("nota_pertencimento", "Pertencimento", TEAL)]:
            fig.add_trace(go.Bar(
                name=nome, x=lis["campus"], y=lis[col], marker_color=cor,
                error_y=dict(type="data", array=lis[f"me_{col}"], color=MUTED),
                text=[fmt(v, 2) for v in lis[col]], textposition="outside",
                textfont=dict(color=TEXT),
                hovertemplate="%{x}<br>" + nome + ": %{y:.2f}<extra></extra>",
            ))
        fig.update_layout(barmode="group")
        fig.update_yaxes(range=[0, 4.6])
        st.plotly_chart(layout(fig, "Bem-estar e pertencimento (ME 95%)", "Média (1–5)"),
                        use_container_width=True)
    with col2:
        fig = go.Figure(go.Bar(
            x=lis["campus"], y=lis["favoravel_pct"],
            marker_color=[CORES_CAMPUS.get(c, STEEL) for c in lis["campus"]],
            error_y=dict(type="data", array=lis["me_favoravel"], color=MUTED),
            text=[f"{fmt(v)}%" for v in lis["favoravel_pct"]],
            textposition="outside", textfont=dict(color=TEXT, size=14),
            hovertemplate="%{x}<br>Favorável: %{y:.1f}%<extra></extra>",
        ))
        fig.update_yaxes(range=[0, (lis["favoravel_pct"] + lis["me_favoravel"]).max() * 1.2],
                         ticksuffix="%")
        st.plotly_chart(layout(fig, "Percentual favorável — notas 4 e 5 (ME 95%)",
                               "Favorável (%)"),
                        use_container_width=True)

    detalhe = lis.copy()
    for col in list(BLOCOS) + ["nota_geral"]:
        detalhe[BLOCOS.get(col, "Média geral")] = detalhe[col].map(lambda v: fmt(v, 2))
    detalhe["ME 95% (média geral)"] = detalhe["me_nota_geral"].map(lambda v: f"±{fmt(v, 2)}")
    detalhe["Favorável"] = detalhe["favoravel_pct"].map(lambda v: f"{fmt(v)}%")
    st.dataframe(
        detalhe.rename(columns={"campus": "Campus", "respondentes": "Respondentes"})
        [["Campus", "Respondentes"] + list(BLOCOS.values())
         + ["Média geral", "ME 95% (média geral)", "Favorável"]],
        use_container_width=True, hide_index=True,
    )
    st.caption("Margem de erro de 95% sobre a média de cada campus. Diferenças "
               "menores que a soma das margens não devem ser lidas como ranking.")

# ================================================================ cruzamento
with tab_cruz:
    lis = listening_por_campus(resp_f)
    por_campus = tabela_saida(adm_f, "campus", ORDEM_CAMPUS)
    cruz = lis.merge(por_campus, on="campus", how="inner")

    eixo = st.selectbox(
        "Indicador de listening no eixo horizontal",
        ["Média geral", "Bem-estar", "Pertencimento", "Favorável (%)"],
    )
    mapa_eixo = {"Média geral": "nota_geral", "Bem-estar": "nota_bem_estar",
                 "Pertencimento": "nota_pertencimento", "Favorável (%)": "favoravel_pct"}
    col_x = mapa_eixo[eixo]

    fig = go.Figure(go.Scatter(
        x=cruz[col_x], y=cruz["taxa_pct"], mode="markers+text",
        text=cruz["campus"], textposition="top center",
        textfont=dict(color=TEXT, size=14),
        marker=dict(
            size=np.sqrt(cruz["base_90"]) * 1.1,
            color=[CORES_CAMPUS.get(c, STEEL) for c in cruz["campus"]],
            line=dict(color=NAVY, width=1.5), opacity=0.92,
        ),
        error_y=dict(type="data", array=cruz["ic95"], color=MUTED),
        hovertemplate=(
            "%{text}<br>" + eixo + ": %{x:.2f}"
            "<br>Saída até 90 dias: %{y:.1f}%<extra></extra>"
        ),
    ))
    # tendência apenas como referência visual (n = 4 campi)
    if len(cruz) >= 3:
        coef = np.polyfit(cruz[col_x], cruz["taxa_pct"], 1)
        xs = np.linspace(cruz[col_x].min(), cruz[col_x].max(), 10)
        fig.add_trace(go.Scatter(
            x=xs, y=np.polyval(coef, xs), mode="lines", name="Tendência (referência)",
            line=dict(color=MUTED, dash="dot", width=1.5), hoverinfo="skip",
        ))
    fig.update_xaxes(title=eixo)
    fig.update_yaxes(ticksuffix="%")
    st.plotly_chart(
        layout(fig, "Listening × saída precoce, por campus (bolha = base de admissões)",
               "Saída até 90 dias (%)", altura=480),
        use_container_width=True,
    )

    pior_saida = cruz.loc[cruz["taxa_pct"].idxmax()]
    melhor_clima = cruz.loc[cruz["nota_geral"].idxmax()]
    st.markdown(
        f"""
        <div class="leitura"><b>Leitura.</b> {pior_saida['campus']} combina a maior
        saída até 90 dias ({fmt(pior_saida['taxa_pct'])}%) com listening na parte
        baixa da tabela, enquanto {melhor_clima['campus']} lidera a média geral de
        clima ({fmt(melhor_clima['nota_geral'], 2)}) e está entre as menores saídas.
        Com apenas quatro campi, a tendência é referência visual, não prova de
        causalidade — mas as duas frentes apontam para o mesmo lugar, e é lá que
        a intervenção na experiência de entrada rende mais.</div>
        """,
        unsafe_allow_html=True,
    )

    detalhe = cruz.copy()
    detalhe["Média geral"] = detalhe["nota_geral"].map(lambda v: fmt(v, 2))
    detalhe["Favorável"] = detalhe["favoravel_pct"].map(lambda v: f"{fmt(v)}%")
    detalhe["Saída até 90 dias"] = detalhe["taxa_pct"].map(lambda v: f"{fmt(v)}%")
    st.dataframe(
        detalhe.rename(columns={"campus": "Campus", "respondentes": "Respondentes",
                                "base_90": "Base admissões (janela completa)"})
        [["Campus", "Respondentes", "Média geral", "Favorável",
          "Base admissões (janela completa)", "Saída até 90 dias"]],
        use_container_width=True, hide_index=True,
    )

st.divider()
st.caption(
    "People Analytics Lab · fase 3 — painel sobre o mart estrela. "
    "Dados 100% sintéticos; nenhum dado real de empresa ou pessoa. "
    "Medidas equivalentes em DAX documentadas em powerbi/medidas.dax."
)
