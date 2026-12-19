"""Fase 6 — painel de metas e bônus com acesso por hierarquia.

Mesmo padrão visual do painel da fase 3. Além da visão consolidada,
o painel tem detalhe por granularidade de nível e tela individual
por gestor, com acesso travado por hierarquia: cada papel gestor
enxerga apenas a própria unidade e a respectiva subárvore de
subordinados, diretos e indiretos.

A seleção do papel gestor na barra lateral simula o login pelo
código da unidade gestora. A restrição é aplicada na base carregada
(acesso_hierarquia.filtrar_visivel), antes de filtros, agregações,
rankings e downloads: unidade fora da subárvore não é apenas
escondida, não entra em nenhuma visão. A tela individual passa por
exigir_acesso antes de exibir metas, resultados ou bônus.

Lê as bases do fechamento produzidas pelo pipeline:

    python python/gerar_estrutura_metas.py
    python python/gerar_template.py --exemplo
    python python/importar_template.py template/template_metas_exemplo.xlsx \
        --resultados dados/resultados_automatizados.csv
    python python/motor_metas_bonus.py
    streamlit run python/painel_metas.py

Dados 100% sintéticos; valores monetários são sintéticos; papéis
identificados por código, sem nomes de pessoas.
"""
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from acesso_hierarquia import (  # noqa: E402
    AcessoNegado, caminho_relativo, descendentes, exigir_acesso,
    filtrar_visivel, gestores_disponiveis, profundidade_relativa,
    subordinados_diretos, subarvore, unidades_visiveis)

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
      .trava {{ border-left-color: {VERMELHO}; }}
    </style>
    """, unsafe_allow_html=True)


def fmt_pct(valor, casas=1):
    return f"{valor:.{casas}f}%".replace(".", ",")


def fmt_num(valor, casas=2):
    return f"{valor:.{casas}f}".replace(".", ",")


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


def cartoes(kpis):
    st.markdown('<div class="kpi-row">' + "".join(
        f'<div class="kpi {classe}"><div class="rotulo">{rotulo}</div>'
        f'<div class="valor"><em>{valor}</em></div>'
        f'<div class="nota">{nota}</div></div>'
        for rotulo, valor, nota, classe in kpis) + "</div>",
        unsafe_allow_html=True)


@st.cache_data
def carregar():
    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    fechamento = pd.read_csv(RAIZ / "dados" / "fechamento_bonus.csv")
    metas = pd.read_csv(RAIZ / "dados" / "metas_com_alcance.csv")
    return estrutura, fechamento, metas


def rotulo_gestor(linha):
    return (f"{linha['unidade_id']} · {linha['papel_gestor']} "
            f"({linha['titular_codigo']}) — {linha['unidade']}")


def tela_unidade(estrutura, fechamento_vis, metas_vis, gestor_id, alvo_id):
    """Tela individual da unidade: metas, resultados, alcances, itens
    qualitativos, travas e fator de bônus. A verificação de acesso é
    a primeira operação; fora da subárvore, nada é exibido."""
    try:
        exigir_acesso(estrutura, gestor_id, alvo_id)
    except AcessoNegado:
        st.error("Acesso negado: a unidade solicitada está fora da "
                 "subárvore do papel gestor autenticado.")
        return
    unidade = estrutura.set_index("unidade_id").loc[alvo_id]
    caminho = caminho_relativo(estrutura, gestor_id, alvo_id)
    nomes = estrutura.set_index("unidade_id")["unidade"]
    st.caption(" › ".join(nomes[uid] for uid in caminho))
    st.subheader(f"{unidade['unidade']} · {unidade['nivel']}")
    st.caption(f"Papel gestor: {unidade['papel_gestor']}"
               + (f" ({unidade['titular_codigo']})"
                  if isinstance(unidade["titular_codigo"], str) else "")
               + f" · Área: {unidade['area']} · Campus: {unidade['campus']}"
               + f" · Headcount: {int(unidade['headcount'])}")

    fech = fechamento_vis[fechamento_vis["unidade_id"] == alvo_id]
    if fech.empty:
        st.markdown(
            '<div class="leitura"><b>Sem metas próprias nesta fase.</b> '
            'A cascata de metas para no nível de coordenação; equipes '
            'constam da estrutura para headcount e contexto operacional, '
            'e o alcance da coordenação responsável é a leitura de '
            'gestão correspondente.</div>', unsafe_allow_html=True)
        return
    linha = fech.iloc[0]
    metas_unidade = metas_vis[metas_vis["unidade_id"] == alvo_id]
    bonus = ("—" if pd.isna(linha["bonus_calculado_sintetico"])
             else fmt_moeda(linha["bonus_calculado_sintetico"]))
    alvo = ("—" if pd.isna(linha["bonus_alvo_sintetico"])
            else fmt_moeda(linha["bonus_alvo_sintetico"]))
    cartoes([
        ("Alcance ponderado", fmt_pct(linha["alcance_ponderado_pct"]),
         "teto de 130% por meta", ""),
        ("Média qualitativa", fmt_num(linha["media_qualitativa"]),
         "notas de 1 a 5 com evidência", "teal"),
        ("Fator bruto → final",
         f"{fmt_num(linha['fator_bruto'], 3)} → "
         f"{fmt_num(linha['fator_final'], 3)}",
         "curva com piso de 80% e teto de 1,30", ""),
        ("Bônus calculado", bonus, f"alvo de {alvo} (sintético)", ""),
        ("Status do fechamento", str(linha["status"]),
         "travas registradas ao lado", "teal"),
    ])
    if linha["travas_aplicadas"] != "—":
        st.markdown(
            f'<div class="leitura trava"><b>Trava aplicada.</b> '
            f'{linha["travas_aplicadas"]}. O fator final já reflete a '
            f'redução; nenhuma redução de bônus aparece sem causa '
            f'nomeada.</div>', unsafe_allow_html=True)
    else:
        st.caption("Nenhuma trava aplicada a esta unidade.")

    quant = metas_unidade[metas_unidade["tipo"] == "quantitativa"] \
        .sort_values("alcance_pct")
    if not quant.empty:
        fig = go.Figure(go.Bar(
            x=quant["alcance_pct"], y=quant["meta_nome"], orientation="h",
            marker_color=[VERMELHO if v < 80 else GOLD if v >= 100 else STEEL
                          for v in quant["alcance_pct"]],
            text=[fmt_pct(v) for v in quant["alcance_pct"]],
            textposition="outside"))
        fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
        fig.add_vline(x=80, line_dash="dot", line_color=VERMELHO)
        st.plotly_chart(layout(fig, "Alcance por meta quantitativa",
                               altura=420), use_container_width=True)
        st.dataframe(quant[["meta_nome", "fonte", "peso_pct", "meta",
                            "resultado", "unidade_medida", "direcao",
                            "alcance_pct", "fator_meta",
                            "origem_resultado"]].rename(columns={
            "meta_nome": "Meta", "fonte": "Sistema fonte",
            "peso_pct": "Peso (%)", "meta": "Meta (valor)",
            "resultado": "Resultado", "unidade_medida": "Unidade",
            "direcao": "Direção", "alcance_pct": "Alcance (%)",
            "fator_meta": "Fator da meta",
            "origem_resultado": "Origem do resultado"}),
            use_container_width=True, hide_index=True)

    quali = metas_unidade[metas_unidade["tipo"] == "qualitativa"]
    if not quali.empty:
        st.subheader("Itens qualitativos")
        st.dataframe(quali[["meta_nome", "peso_pct", "nota_qualitativa",
                            "alcance_pct", "fator_meta",
                            "evidencia"]].rename(columns={
            "meta_nome": "Item", "peso_pct": "Peso (%)",
            "nota_qualitativa": "Nota (1 a 5)",
            "alcance_pct": "Alcance (%)", "fator_meta": "Fator do item",
            "evidencia": "Evidência registrada"}),
            use_container_width=True, hide_index=True)
        st.caption("Nota sem evidência não entra no fechamento; média "
                   "abaixo de 3,0 reduz o fator à metade e avaliação "
                   "incompleta retém o bônus até a regularização.")


def main():
    st.title("Empresa fictícia — metas e bônus")
    st.caption("Fase 6 · cascata de metas, fechamento anual, travas de "
               "governança e acesso por hierarquia · dados 100% sintéticos")
    try:
        estrutura, fechamento, metas = carregar()
    except FileNotFoundError:
        st.error("Bases do fechamento não encontradas. Rodar o pipeline da "
                 "fase 6 antes do painel: gerar_estrutura_metas.py, "
                 "gerar_template.py, importar_template.py e "
                 "motor_metas_bonus.py.")
        return

    # --- simulação de login: papel gestor pelo código da unidade ---
    gestores = gestores_disponiveis(estrutura)
    rotulos = {rotulo_gestor(linha): linha["unidade_id"]
               for _, linha in gestores.iterrows()}
    with st.sidebar:
        st.header("Acesso do gestor")
        rotulo = st.selectbox(
            "Papel gestor (simulação de login)", list(rotulos),
            help="Em ambiente real, a identidade viria da autenticação "
                 "corporativa. A seleção simula o vínculo do papel com "
                 "a unidade gestora.")
        gestor_id = rotulos[rotulo]
        visiveis = subarvore(estrutura, gestor_id)
        st.caption(f"Universo visível: {len(visiveis)} de "
                   f"{len(estrutura)} unidades — a própria unidade e os "
                   f"subordinados, diretos e indiretos. Unidade fora da "
                   f"subárvore não entra em visão, filtro, ranking ou "
                   f"download.")

        # árvore navegável restrita à subárvore
        arvore = unidades_visiveis(estrutura, gestor_id)
        opcoes, mapa_opcao = [], {}
        for _, linha in arvore.iterrows():
            profundidade = profundidade_relativa(
                estrutura, gestor_id, linha["unidade_id"])
            texto = ("— " * profundidade
                     + f"{linha['unidade']} ({linha['nivel']})")
            opcoes.append(texto)
            mapa_opcao[texto] = linha["unidade_id"]
        st.header("Árvore de subordinados")
        selecionada = st.selectbox("Unidade para detalhe", opcoes)
        alvo_id = mapa_opcao[selecionada]

        with st.expander("Verificação de acesso"):
            codigo = st.text_input(
                "Código de unidade para teste",
                help="Consulta apenas se o acesso é permitido; nenhum "
                     "dado da unidade é exibido em caso de negação.")
            if st.button("Verificar") and codigo.strip():
                try:
                    exigir_acesso(estrutura, gestor_id, codigo.strip())
                    st.success("Acesso permitido: unidade dentro da "
                               "subárvore do papel gestor.")
                except AcessoNegado:
                    st.error("Acesso negado: unidade fora da subárvore "
                             "do papel gestor.")

    # --- restrição aplicada na base, antes de qualquer visão ---
    fechamento_vis = filtrar_visivel(fechamento, estrutura, gestor_id)
    metas_vis = filtrar_visivel(metas, estrutura, gestor_id)
    elegiveis = fechamento_vis[
        fechamento_vis["bonus_calculado_sintetico"].notna()]

    with st.sidebar:
        st.header("Filtros do recorte visível")
        campi = st.multiselect("Campus", sorted(
            c for c in elegiveis["campus"].unique() if c != "Todos"),
            default=sorted(c for c in elegiveis["campus"].unique()
                           if c != "Todos"))
        areas = st.multiselect("Área", sorted(
            a for a in elegiveis["area"].unique() if a != "—"),
            default=sorted(a for a in elegiveis["area"].unique()
                           if a != "—"))
        niveis = st.multiselect("Nível", ["Diretoria", "Área", "Gerência",
                                          "Coordenação"],
                                default=["Diretoria", "Área", "Gerência",
                                         "Coordenação"])
        st.caption("Método: alcance com teto de 130%, piso de pagamento "
                   "em 80%, fator ponderado pelos pesos e travas "
                   "corporativa, de qualidade e qualitativa registradas "
                   "por unidade.")

    mascara = (elegiveis["nivel"].isin(niveis)
               & ((elegiveis["campus"].isin(campi))
                  | (elegiveis["campus"] == "Todos"))
               & ((elegiveis["area"].isin(areas))
                  | (elegiveis["area"] == "—")))
    base = elegiveis[mascara]
    metas_base = metas_vis[metas_vis["unidade_id"].isin(base["unidade_id"])]

    propria = fechamento_vis[fechamento_vis["unidade_id"] == gestor_id]
    com_trava = base[base["travas_aplicadas"] != "—"] if not base.empty \
        else base
    kpis = []
    if not propria.empty:
        kpis.append(("Alcance da própria unidade",
                     fmt_pct(propria.iloc[0]["alcance_ponderado_pct"]),
                     propria.iloc[0]["unidade"], ""))
    if not base.empty:
        kpis += [
            ("Alcance médio do recorte visível",
             fmt_pct(base["alcance_ponderado_pct"].mean()),
             f"{len(base)} unidades elegíveis visíveis", ""),
            ("Metas acima de 100%",
             fmt_pct((metas_base["alcance_pct"] >= 100).mean() * 100)
             if not metas_base.empty else "—",
             "sobre metas e itens do recorte visível", "teal"),
            ("Bônus calculado do recorte",
             fmt_moeda(base["bonus_calculado_sintetico"].sum()),
             f"alvo de {fmt_moeda(base['bonus_alvo_sintetico'].sum())}",
             ""),
            ("Unidades com trava", str(len(com_trava)),
             "causa registrada por unidade", "teal"),
        ]
    if kpis:
        cartoes(kpis)
    if base.empty:
        st.warning("Nenhuma unidade elegível no recorte visível com os "
                   "filtros atuais. A tela do gestor e os subordinados "
                   "seguem disponíveis nas abas.")

    (aba_gestor, aba_subordinados, aba_geral, aba_metas, aba_ranking,
     aba_bonus, aba_quali) = st.tabs([
        "Tela do gestor", "Subordinados", "Visão do recorte",
        "Alcance por meta", "Ranking", "Bônus e travas",
        "Itens qualitativos"])

    with aba_gestor:
        tela_unidade(estrutura, fechamento_vis, metas_vis,
                     gestor_id, alvo_id)

    with aba_subordinados:
        diretos = subordinados_diretos(estrutura, gestor_id)
        todos = descendentes(estrutura, gestor_id)
        st.caption(f"{len(diretos)} subordinados diretos · {len(todos)} "
                   f"subordinados no total, diretos e indiretos · "
                   f"consolidação restrita à subárvore do papel gestor.")
        sub_fech = fechamento_vis[
            fechamento_vis["unidade_id"].isin(todos)]
        if not diretos:
            st.markdown(
                '<div class="leitura"><b>Sem subordinados.</b> A unidade '
                'do papel gestor é folha da hierarquia com metas; a '
                'leitura de gestão é a própria tela.</div>',
                unsafe_allow_html=True)
        else:
            estrutura_idx = estrutura.set_index("unidade_id")
            linhas = []
            for uid in diretos:
                info = estrutura_idx.loc[uid]
                fech = fechamento_vis[fechamento_vis["unidade_id"] == uid]
                if fech.empty:
                    linhas.append([info["unidade"], info["nivel"],
                                   info["campus"], int(info["headcount"]),
                                   None, None, None, "sem metas próprias"])
                else:
                    f = fech.iloc[0]
                    linhas.append([info["unidade"], info["nivel"],
                                   info["campus"], int(info["headcount"]),
                                   f["alcance_ponderado_pct"],
                                   f["fator_final"],
                                   f["bonus_calculado_sintetico"],
                                   f["travas_aplicadas"]])
            st.subheader("Subordinados diretos")
            st.dataframe(pd.DataFrame(linhas, columns=[
                "Unidade", "Nível", "Campus", "Headcount",
                "Alcance ponderado (%)", "Fator final",
                "Bônus calculado (sintético)", "Travas"]),
                use_container_width=True, hide_index=True)
        if not sub_fech.empty:
            por_nivel = (sub_fech.groupby("nivel")
                         ["alcance_ponderado_pct"].agg(["mean", "count"])
                         .reindex(["Diretoria", "Área", "Gerência",
                                   "Coordenação"]).dropna())
            fig = go.Figure(go.Bar(
                x=por_nivel["mean"], y=por_nivel.index, orientation="h",
                marker_color=STEEL,
                text=[fmt_pct(v) for v in por_nivel["mean"]],
                textposition="outside"))
            fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
            st.plotly_chart(layout(
                fig, "Alcance médio dos subordinados por nível "
                     "(diretos e indiretos)"), use_container_width=True)
            st.subheader("Consolidado dos subordinados")
            st.dataframe(sub_fech[["unidade", "nivel", "area", "campus",
                                   "alcance_ponderado_pct",
                                   "media_qualitativa", "fator_final",
                                   "bonus_calculado_sintetico",
                                   "travas_aplicadas"]].rename(columns={
                "unidade": "Unidade", "nivel": "Nível", "area": "Área",
                "campus": "Campus",
                "alcance_ponderado_pct": "Alcance ponderado (%)",
                "media_qualitativa": "Média qualitativa",
                "fator_final": "Fator final",
                "bonus_calculado_sintetico": "Bônus calculado (sintético)",
                "travas_aplicadas": "Travas"}),
                use_container_width=True, hide_index=True)
            st.download_button(
                "Baixar fechamento dos subordinados (CSV)",
                sub_fech.to_csv(index=False).encode("utf-8"),
                file_name="fechamento_subordinados.csv", mime="text/csv")

    if base.empty:
        return

    with aba_geral:
        por_campus = (base[base["campus"] != "Todos"]
                      .groupby("campus")["alcance_ponderado_pct"].mean()
                      .sort_values())
        if not por_campus.empty:
            fig = go.Figure(go.Bar(
                x=por_campus.values, y=por_campus.index, orientation="h",
                marker_color=[GOLD if v == por_campus.max() else STEEL
                              for v in por_campus.values],
                text=[fmt_pct(v) for v in por_campus.values],
                textposition="outside"))
            fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
            st.plotly_chart(layout(
                fig, "Alcance ponderado médio por campus (recorte visível)"),
                use_container_width=True)
        por_area = (base[base["area"] != "—"]
                    .groupby("area")["alcance_ponderado_pct"].mean()
                    .sort_values())
        if not por_area.empty:
            fig = go.Figure(go.Bar(
                x=por_area.values, y=por_area.index, orientation="h",
                marker_color=STEEL,
                text=[fmt_pct(v) for v in por_area.values],
                textposition="outside"))
            fig.add_vline(x=100, line_dash="dash", line_color=TEAL)
            st.plotly_chart(layout(
                fig, "Alcance ponderado médio por área (recorte visível)"),
                use_container_width=True)
        st.markdown(
            '<div class="leitura"><b>Leitura executiva.</b> Todas as '
            'visões refletem somente a subárvore do papel gestor '
            'autenticado. Alcance, fator de pagamento e travas são '
            'grandezas distintas: a curva tem piso e teto, e cada '
            'redução por trava tem causa nomeada na aba de bônus e na '
            'tela individual da unidade.</div>', unsafe_allow_html=True)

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
            fig, "Alcance médio por meta no recorte visível (dourado: "
                 "quantitativa; verde-azulado: qualitativa)", altura=520),
            use_container_width=True)
        st.caption("Linha tracejada em 100% é a meta; linha pontilhada "
                   "em 80% é o piso de pagamento por meta.")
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
        st.plotly_chart(layout(
            fig, "Ranking de alcance ponderado no recorte visível — 15 "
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
        st.plotly_chart(layout(
            fig, "Bônus alvo e calculado por nível no recorte visível "
                 "(valores sintéticos)"), use_container_width=True)
        st.subheader("Unidades com trava aplicada")
        if com_trava.empty:
            st.caption("Nenhuma trava no recorte visível selecionado.")
        else:
            st.dataframe(com_trava[["unidade", "nivel", "area", "campus",
                                    "fator_bruto", "fator_final",
                                    "travas_aplicadas"]].rename(columns={
                "unidade": "Unidade", "nivel": "Nível", "area": "Área",
                "campus": "Campus", "fator_bruto": "Fator bruto",
                "fator_final": "Fator final", "travas_aplicadas": "Trava"}),
                use_container_width=True, hide_index=True)
        st.download_button(
            "Baixar fechamento do recorte visível (CSV)",
            base.to_csv(index=False).encode("utf-8"),
            file_name="fechamento_bonus_recorte_visivel.csv",
            mime="text/csv")

    with aba_quali:
        quali = metas_base[metas_base["tipo"] == "qualitativa"]
        distribuicao = (quali["nota_qualitativa"].value_counts()
                        .reindex([1, 2, 3, 4, 5], fill_value=0))
        fig = go.Figure(go.Bar(
            x=[str(int(n)) for n in distribuicao.index],
            y=distribuicao.values,
            marker_color=[VERMELHO, VERMELHO, STEEL, TEAL, GOLD],
            text=distribuicao.values, textposition="outside"))
        st.plotly_chart(layout(
            fig, "Distribuição das notas qualitativas no recorte visível "
                 "(1 a 5, preenchimento manual)"),
            use_container_width=True)
        por_item = (quali.groupby("meta_nome")["nota_qualitativa"].mean()
                    .sort_values())
        fig = go.Figure(go.Bar(
            x=por_item.values, y=por_item.index, orientation="h",
            marker_color=TEAL,
            text=[fmt_num(v) for v in por_item.values],
            textposition="outside"))
        fig.add_vline(x=3, line_dash="dot", line_color=VERMELHO)
        st.plotly_chart(layout(fig, "Nota média por item qualitativo"),
                        use_container_width=True)
        st.caption("Linha pontilhada em 3,0: média qualitativa da "
                   "unidade abaixo desse valor reduz o fator à metade; "
                   "avaliação incompleta retém o bônus até a "
                   "regularização.")


if __name__ == "__main__":
    main()
