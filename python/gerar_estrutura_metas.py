"""Fase 6 — estrutura hierárquica, cascata de metas e resultados sintéticos.

Gera, com semente fixa 42 e dados 100% sintéticos rotulados:
- dados/estrutura.csv: empresa, diretorias, áreas, gerências de campus,
  coordenações e equipes da empresa fictícia, com papéis gestores
  identificados por código, sem nomes de pessoas;
- dados/metas.csv: cascata de metas quantitativas e itens qualitativos
  por unidade, com peso, direção, fonte e regra de leitura;
- dados/resultados_automatizados.csv: resultados quantitativos como
  extraídos dos sistemas fonte, para importação automatizada;
- dados/avaliacoes_qualitativas_sinteticas.csv: avaliações qualitativas
  sintéticas, usadas apenas para montar o template de exemplo. No ciclo
  real, itens qualitativos são preenchidos manualmente no template.

Premissas plantadas, coerentes com as fases anteriores: pressão maior de
turnover precoce e absenteísmo em Natal; clima mais favorável em Belo
Horizonte; dispersão moderada de alcance entre unidades, para que
faixas, travas e ranking sejam exercitados sem resultado caricatural.

Rodar da raiz do projeto:
    python python/gerar_estrutura_metas.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
SEED = 42
ANO = 2026

CAMPI = ["Natal", "São Paulo", "Curitiba", "Belo Horizonte"]
# presença das áreas por campus; operações existem nos quatro campi
PRESENCA = {
    "Atendimento": CAMPI,
    "Vendas": CAMPI,
    "Suporte técnico": CAMPI,
    "Backoffice": CAMPI,
    "Pessoas e Cultura": CAMPI,
    "Tecnologia e Dados": ["São Paulo", "Curitiba", "Belo Horizonte"],
}
DIRETORIAS = {
    "Diretoria de Operações": ["Atendimento", "Suporte técnico", "Backoffice"],
    "Diretoria Comercial": ["Vendas"],
    "Diretoria de Pessoas e Cultura": ["Pessoas e Cultura"],
    "Diretoria de Tecnologia e Dados": ["Tecnologia e Dados"],
}
AREA_DIRETORIA = {a: d for d, areas in DIRETORIAS.items() for a in areas}
SIGLA_AREA = {
    "Atendimento": "ATE", "Vendas": "VEN", "Suporte técnico": "SUP",
    "Backoffice": "BKO", "Pessoas e Cultura": "PES",
    "Tecnologia e Dados": "TEC",
}
SIGLA_CAMPUS = {"Natal": "NAT", "São Paulo": "SAO", "Curitiba": "CWB",
                "Belo Horizonte": "BHZ"}
# porte relativo por campus, usado na repartição de metas absolutas
PORTE_CAMPUS = {"Natal": 0.34, "São Paulo": 0.29, "Curitiba": 0.20,
                "Belo Horizonte": 0.17}
MODO_PREDOMINANTE = {
    "Atendimento": "Presencial", "Vendas": "Híbrido",
    "Suporte técnico": "Híbrido", "Backoffice": "Remoto",
    "Pessoas e Cultura": "Híbrido", "Tecnologia e Dados": "Remoto",
}
SALARIO_BASE = {"Diretoria": 28000, "Área": 21000, "Gerência": 15000,
                "Coordenação": 9500}
BONUS_ALVO_PCT = {"Diretoria": 40, "Área": 35, "Gerência": 30,
                  "Coordenação": 20}

# catálogo de metas quantitativas: meta corporativa de referência,
# direção de leitura e sistema fonte da importação automatizada
CATALOGO = {
    "REC": ("Receita líquida", "R$ mil", "maior_melhor", 480000, "ERP financeiro"),
    "CSAT": ("Satisfação do cliente", "%", "maior_melhor", 86.0, "Pesquisa de satisfação"),
    "QA": ("Qualidade do atendimento", "%", "maior_melhor", 92.0, "Monitoria de qualidade"),
    "SLA": ("Cumprimento de SLA", "%", "maior_melhor", 95.0, "Plataforma de atendimento"),
    "CONV": ("Conversão de vendas", "%", "maior_melhor", 18.0, "CRM"),
    "PROD": ("Produtividade", "índice", "maior_melhor", 100.0, "Plataforma operacional"),
    "CUSTO": ("Custo por atendimento", "R$", "menor_melhor", 42.0, "ERP financeiro"),
    "TO90": ("Turnover até 90 dias", "%", "menor_melhor", 22.0, "Sistema de RH"),
    "ABS": ("Absenteísmo", "%", "menor_melhor", 4.5, "Sistema de ponto"),
    "CLIMA": ("Clima favorável", "%", "maior_melhor", 62.0, "Pesquisa de clima"),
}
# metas por área com peso bruto; a normalização para 100% ocorre na cascata,
# reservando 20% do score aos itens qualitativos
METAS_AREA = {
    "Atendimento": {"CSAT": 25, "QA": 20, "SLA": 20, "TO90": 10, "ABS": 5, "CLIMA": 5, "CUSTO": 5},
    "Vendas": {"REC": 30, "CONV": 25, "CSAT": 15, "TO90": 10, "ABS": 5, "CLIMA": 5},
    "Suporte técnico": {"SLA": 25, "CSAT": 20, "QA": 15, "PROD": 15, "TO90": 10, "CLIMA": 5},
    "Backoffice": {"PROD": 25, "SLA": 20, "QA": 20, "CUSTO": 10, "ABS": 10, "CLIMA": 5},
    "Pessoas e Cultura": {"TO90": 25, "ABS": 20, "CLIMA": 25, "SLA": 10, "PROD": 10},
    "Tecnologia e Dados": {"SLA": 30, "PROD": 25, "QA": 15, "CLIMA": 10, "TO90": 10},
}
METAS_EMPRESA = {"REC": 30, "CSAT": 20, "TO90": 15, "ABS": 10, "CLIMA": 15}
ITENS_QUALITATIVOS = {
    "QLI": "Liderança e desenvolvimento de pessoas",
    "QCO": "Colaboração interáreas",
    "QIN": "Inovação e melhoria contínua",
    "QRI": "Conformidade e gestão de riscos",
}
PESO_QUALITATIVO_TOTAL = 20.0

# efeito plantado por campus sobre o resultado, em fração da meta;
# sinal positivo significa resultado numericamente maior
EFEITO_CAMPUS = {
    "Natal": {"TO90": 0.16, "ABS": 0.14, "CLIMA": -0.05, "CSAT": -0.02},
    "São Paulo": {"TO90": 0.02, "CUSTO": 0.05},
    "Curitiba": {"QA": 0.02, "SLA": 0.01},
    "Belo Horizonte": {"CLIMA": 0.06, "TO90": -0.06, "ABS": -0.05},
}


def gerar_estrutura(rng):
    linhas = []
    contador_gestor = [0]

    def gestor():
        contador_gestor[0] += 1
        return f"GES-{contador_gestor[0]:03d}"

    def adicionar(unidade_id, nome, nivel, pai, diretoria, area, campus,
                  papel, headcount, modo):
        salario = BONUS = None
        if nivel in SALARIO_BASE:
            salario = round(SALARIO_BASE[nivel] * float(rng.normal(1, 0.06)), 2)
            BONUS = BONUS_ALVO_PCT[nivel]
        linhas.append({
            "unidade_id": unidade_id, "unidade": nome, "nivel": nivel,
            "unidade_pai_id": pai, "diretoria": diretoria, "area": area,
            "campus": campus, "papel_gestor": papel,
            "titular_codigo": gestor() if nivel != "Equipe" else "",
            "headcount": int(headcount), "modo_predominante": modo,
            "salario_mensal_sintetico": salario, "bonus_alvo_pct": BONUS,
            "dado_sintetico": "sim",
        })

    adicionar("EMP", "Empresa", "Empresa", "", "Empresa", "Empresa",
              "Todos", "Presidência", 0, "—")
    for diretoria in DIRETORIAS:
        sigla = {"Diretoria de Operações": "DOP", "Diretoria Comercial": "DCO",
                 "Diretoria de Pessoas e Cultura": "DPC",
                 "Diretoria de Tecnologia e Dados": "DTD"}[diretoria]
        adicionar(sigla, diretoria, "Diretoria", "EMP", diretoria,
                  "—", "Todos", diretoria.replace("Diretoria", "Diretor(a)"),
                  0, "—")
    for area, campi in PRESENCA.items():
        sigla_area = SIGLA_AREA[area]
        diretoria = AREA_DIRETORIA[area]
        sigla_dir = [k for k, v in
                     {"DOP": "Diretoria de Operações", "DCO": "Diretoria Comercial",
                      "DPC": "Diretoria de Pessoas e Cultura",
                      "DTD": "Diretoria de Tecnologia e Dados"}.items()
                     if v == diretoria][0]
        adicionar(sigla_area, area, "Área", sigla_dir, diretoria, area,
                  "Todos", f"Gerente executivo(a) de {area}", 0,
                  MODO_PREDOMINANTE[area])
        for campus in campi:
            ger_id = f"{sigla_area}-{SIGLA_CAMPUS[campus]}"
            base_hc = {"Atendimento": 420, "Vendas": 180, "Suporte técnico": 150,
                       "Backoffice": 120, "Pessoas e Cultura": 28,
                       "Tecnologia e Dados": 65}[area]
            hc_ger = base_hc * PORTE_CAMPUS[campus] / 0.25
            adicionar(ger_id, f"{area} — {campus}", "Gerência", sigla_area,
                      diretoria, area, campus,
                      f"Gerente de {area} ({campus})", round(hc_ger),
                      MODO_PREDOMINANTE[area])
            n_coord = 3 if hc_ger >= 220 else 2
            for c in range(1, n_coord + 1):
                coord_id = f"{ger_id}-C{c}"
                hc_coord = hc_ger / n_coord
                adicionar(coord_id, f"{area} — {campus} · Coordenação {c}",
                          "Coordenação", ger_id, diretoria, area, campus,
                          f"Coordenador(a) de {area} ({campus})",
                          round(hc_coord), MODO_PREDOMINANTE[area])
                for e in range(1, 3):
                    adicionar(f"{coord_id}-E{e}",
                              f"{area} — {campus} · Equipe {c}.{e}",
                              "Equipe", coord_id, diretoria, area, campus,
                              "Supervisão de equipe", round(hc_coord / 2),
                              MODO_PREDOMINANTE[area])
    estrutura = pd.DataFrame(linhas)
    # headcount consolidado de baixo para cima nos níveis de gestão
    hc = estrutura.set_index("unidade_id")["headcount"].to_dict()
    for nivel in ["Coordenação", "Gerência", "Área", "Diretoria", "Empresa"]:
        for _, linha in estrutura[estrutura["nivel"] == nivel].iterrows():
            filhos = estrutura[estrutura["unidade_pai_id"] == linha["unidade_id"]]
            if len(filhos):
                hc[linha["unidade_id"]] = int(sum(hc[f] for f in filhos["unidade_id"]))
    estrutura["headcount"] = estrutura["unidade_id"].map(hc)
    return estrutura


def metas_da_unidade(linha):
    """Retorna {meta_id: peso_bruto} conforme o nível da unidade."""
    if linha["nivel"] == "Empresa":
        return dict(METAS_EMPRESA)
    if linha["nivel"] == "Diretoria":
        areas = DIRETORIAS[linha["diretoria"]]
        combinado = {}
        for area in areas:
            for meta, peso in METAS_AREA[area].items():
                combinado[meta] = combinado.get(meta, 0) + peso / len(areas)
        return combinado
    return dict(METAS_AREA[linha["area"]])


def meta_unidade(meta_id, linha, rng):
    """Meta da unidade a partir da referência corporativa.

    Metas absolutas são repartidas pelo porte; metas percentuais e de
    índice recebem variação pequena e declarada por campus, para que a
    cascata não exija o mesmo número de contextos distintos.
    """
    referencia = CATALOGO[meta_id][3]
    if meta_id == "REC":
        if linha["nivel"] == "Empresa":
            return referencia
        if linha["nivel"] == "Diretoria":
            return referencia if linha["area"] == "—" and "Comercial" in linha["diretoria"] else referencia * 0.35
        if linha["nivel"] == "Área":
            return referencia
        fator_nivel = {"Gerência": PORTE_CAMPUS.get(linha["campus"], 0.25),
                       "Coordenação": PORTE_CAMPUS.get(linha["campus"], 0.25) / 2.5}
        return round(referencia * fator_nivel.get(linha["nivel"], 1), 1)
    variacao = float(rng.normal(0, 0.008))
    return round(referencia * (1 + variacao), 2)


def resultado_sintetico(meta_id, linha, meta, rng):
    efeito = EFEITO_CAMPUS.get(linha["campus"], {}).get(meta_id, 0.0)
    dispersao = 0.055
    fator = 1 + efeito + float(rng.normal(0.005, dispersao))
    return round(meta * fator, 2)


def gerar_metas_e_resultados(estrutura, rng):
    metas, resultados, avaliacoes = [], [], []
    unidades = estrutura[estrutura["nivel"] != "Equipe"]
    for _, linha in unidades.iterrows():
        brutos = metas_da_unidade(linha)
        soma = sum(brutos.values())
        peso_quant = 100 - PESO_QUALITATIVO_TOTAL
        for meta_id, peso_bruto in sorted(brutos.items()):
            nome, unidade, direcao, _, fonte = CATALOGO[meta_id]
            meta = meta_unidade(meta_id, linha, rng)
            peso = round(peso_quant * peso_bruto / soma, 2)
            metas.append({
                "unidade_id": linha["unidade_id"], "meta_id": meta_id,
                "meta_nome": nome, "tipo": "quantitativa", "fonte": fonte,
                "unidade_medida": unidade, "direcao": direcao,
                "peso_pct": peso, "meta": meta, "ano": ANO,
                "dado_sintetico": "sim",
            })
            resultados.append({
                "unidade_id": linha["unidade_id"], "meta_id": meta_id,
                "resultado": resultado_sintetico(meta_id, linha, meta, rng),
                "sistema_fonte": fonte, "extraido_em": f"{ANO}-12-31",
                "dado_sintetico": "sim",
            })
        peso_item = PESO_QUALITATIVO_TOTAL / len(ITENS_QUALITATIVOS)
        for item_id, nome in ITENS_QUALITATIVOS.items():
            metas.append({
                "unidade_id": linha["unidade_id"], "meta_id": item_id,
                "meta_nome": nome, "tipo": "qualitativa",
                "fonte": "Avaliação manual no template",
                "unidade_medida": "nota 1 a 5", "direcao": "maior_melhor",
                "peso_pct": peso_item, "meta": 4.0, "ano": ANO,
                "dado_sintetico": "sim",
            })
            nota = int(np.clip(round(rng.normal(3.8, 0.7)), 1, 5))
            avaliacoes.append({
                "unidade_id": linha["unidade_id"], "meta_id": item_id,
                "nota": nota,
                "evidencia": "Evidência sintética registrada para o template de exemplo.",
                "avaliador_papel": "Gestão imediata",
                "data_avaliacao": f"{ANO}-12-20", "dado_sintetico": "sim",
            })
    return pd.DataFrame(metas), pd.DataFrame(resultados), pd.DataFrame(avaliacoes)


def main():
    rng = np.random.default_rng(SEED)
    estrutura = gerar_estrutura(rng)
    metas, resultados, avaliacoes = gerar_metas_e_resultados(estrutura, rng)
    (RAIZ / "dados").mkdir(exist_ok=True)
    estrutura.to_csv(RAIZ / "dados" / "estrutura.csv", index=False)
    metas.to_csv(RAIZ / "dados" / "metas.csv", index=False)
    resultados.to_csv(RAIZ / "dados" / "resultados_automatizados.csv", index=False)
    avaliacoes.to_csv(RAIZ / "dados" / "avaliacoes_qualitativas_sinteticas.csv",
                      index=False)
    soma_pesos = metas.groupby("unidade_id")["peso_pct"].sum()
    assert soma_pesos.between(99.5, 100.5).all(), "pesos fora de 100% por unidade"
    print(f"estrutura: {len(estrutura)} unidades "
          f"({(estrutura['nivel'] == 'Equipe').sum()} equipes)")
    print(f"metas em cascata: {len(metas)} linhas "
          f"({(metas['tipo'] == 'quantitativa').sum()} quantitativas, "
          f"{(metas['tipo'] == 'qualitativa').sum()} qualitativas)")
    print(f"resultados automatizados: {len(resultados)} linhas")
    print("arquivos em dados/: estrutura.csv, metas.csv, "
          "resultados_automatizados.csv, avaliacoes_qualitativas_sinteticas.csv")


if __name__ == "__main__":
    main()
