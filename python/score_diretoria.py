"""Score da etapa de diretoria (fase 5).

Mesmo metodo da metodologia: populacao em log com peso 3,
contagens como taxa por 100 mil habitantes, pesos e direcoes
declarados, normalizacao min-max e media ponderada.

Conjunto classificatorio: 17 candidatas restantes apos a
exclusao qualitativa de Rio de Janeiro, Brasilia e Porto Alegre.
As 4 cidades com presenca atual entram apenas como referencia
comparativa: sao projetadas na escala min-max das 17, sem
participar da normalizacao e sem efeito classificatorio.

Populacao das cidades atuais: IBGE, Estimativas da Populacao,
referencia em 1o de julho de 2025. Demais variaveis sinteticas
rotuladas, geradas com semente fixa 42 pelas mesmas
distribuicoes do gerador das candidatas.
"""
import csv
import json
import math
import random
from pathlib import Path

BASE = (Path.home() / "workspace/desenvolvimento-profissional/"
        "people-analytics-lab/dados/candidatas.csv")
SAIDA = Path(__file__).resolve().parent

EXCLUIDAS = {"Rio de Janeiro", "Brasília", "Porto Alegre"}

# cidade, uf, regiao, populacao IBGE 2025
ATUAIS = [
    ("Natal", "RN", "Nordeste", 784_249),
    ("São Paulo", "SP", "Sudeste", 11_904_961),
    ("Curitiba", "PR", "Sul", 1_830_795),
    ("Belo Horizonte", "MG", "Sudeste", 2_415_872),
]

VARS = [
    ("populacao", 3, 1),
    ("faixa_18_35_pct_sintetico", 7, 1),
    ("escolaridade_media_anos_sintetico", 6, 1),
    ("universidades_sintetico", 5, 1),
    ("nivel_ingles_pct_sintetico", 4, 1),
    ("concorrencia_empresas_sintetico", 6, -1),
    ("imoveis_disponiveis_sintetico", 6, 1),
    ("preco_m2_sintetico", 7, -1),
    ("criminalidade_taxa_100k_sintetico", 5, -1),
    ("grandes_empresas_sintetico", 3, 1),
    ("incentivos_fiscais_indice_sintetico", 7, 1),
    ("estabilidade_institucional_indice_sintetico", 5, 1),
    ("processos_trabalhistas_taxa_sintetico", 4, -1),
    ("forca_sindical_indice_sintetico", 3, -1),
    ("voos_semanais_sintetico", 4, 1),
    ("horas_voo_sao_paulo_sintetico", 4, -1),
]
CONTAGENS = {
    "universidades_sintetico", "concorrencia_empresas_sintetico",
    "imoveis_disponiveis_sintetico", "grandes_empresas_sintetico",
    "voos_semanais_sintetico",
}
DIMENSOES = {
    "Labor Workforce": VARS[0:6],
    "Structure": VARS[6:10],
    "Incentives": VARS[10:14],
    "Services": VARS[14:16],
}


def limitado(v, lo, hi):
    return max(lo, min(hi, v))


def gerar_atuais():
    random.seed(42)
    linhas = []
    for cidade, uf, regiao, pop in ATUAIS:
        escala = math.log10(pop / 400_000)
        linhas.append({
            "cidade": cidade, "uf": uf, "regiao": regiao,
            "populacao": pop,
            "faixa_18_35_pct_sintetico": round(
                limitado(random.gauss(29, 2.5), 22, 36), 1),
            "escolaridade_media_anos_sintetico": round(
                limitado(random.gauss(10.5, 0.9), 8.5, 12.5), 1),
            "universidades_sintetico": max(
                1, round(random.gauss(6 + 14 * escala, 3))),
            "nivel_ingles_pct_sintetico": round(
                limitado(random.gauss(8, 3), 2, 18), 1),
            "concorrencia_empresas_sintetico": max(
                0, round(random.gauss(4 + 10 * escala, 3))),
            "imoveis_disponiveis_sintetico": max(
                1, round(random.gauss(10 + 18 * escala, 6))),
            "preco_m2_sintetico": round(
                limitado(random.gauss(55, 18), 25, 110), 2),
            "criminalidade_taxa_100k_sintetico": round(
                limitado(random.gauss(32, 11), 12, 60), 1),
            "grandes_empresas_sintetico": max(
                1, round(random.gauss(25 + 90 * escala, 20))),
            "incentivos_fiscais_indice_sintetico": round(
                limitado(random.gauss(5.5, 1.8), 1, 10), 1),
            "estabilidade_institucional_indice_sintetico": round(
                limitado(random.gauss(6, 1.5), 2, 10), 1),
            "processos_trabalhistas_taxa_sintetico": round(
                limitado(random.gauss(14, 4.5), 5, 28), 1),
            "forca_sindical_indice_sintetico": round(
                limitado(random.gauss(5, 1.7), 1, 10), 1),
            "voos_semanais_sintetico": max(
                7, round(random.gauss(60 + 220 * escala, 45))),
            "horas_voo_sao_paulo_sintetico": round(
                limitado(random.uniform(0.8, 4.2), 0.8, 4.2), 1),
        })
    return linhas


def valor(row, name):
    v = float(row[name])
    if name == "populacao":
        return math.log(v)
    if name in CONTAGENS:
        return v / float(row["populacao"]) * 100_000
    return v


def pontuar(referencia, linhas):
    """Normaliza pela referencia; projeta linhas nessa escala."""
    escalas = {}
    for name, w, d in VARS:
        vals = [valor(r, name) for r in referencia]
        escalas[name] = (min(vals), max(vals), d)
    total = sum(w for _, w, _ in VARS)
    saida = []
    for row in linhas:
        score = 0.0
        dims = {}
        for dim, vars_dim in DIMENSOES.items():
            peso_dim = sum(w for _, w, _ in vars_dim)
            soma = 0.0
            for name, w, d in vars_dim:
                lo, hi, direcao = escalas[name]
                v = valor(row, name)
                n = (100 * (v - lo) / (hi - lo) if direcao > 0
                     else 100 * (hi - v) / (hi - lo))
                soma += w * n
            dims[dim] = soma / peso_dim
            score += soma
        saida.append({
            "cidade": row["cidade"], "uf": row["uf"],
            "regiao": row["regiao"],
            "populacao": int(float(row["populacao"])),
            "score": score / total,
            "dimensoes": dims,
        })
    return saida


rows = list(csv.DictReader(BASE.open(encoding="utf-8")))
original = pontuar(rows, rows)
restantes = [r for r in rows if r["cidade"] not in EXCLUIDAS]
assert len(restantes) == 17
novo = pontuar(restantes, restantes)
atuais = pontuar(restantes, gerar_atuais())

orig_pos = {r["cidade"]: i + 1 for i, r in enumerate(
    sorted(original, key=lambda x: -x["score"]))}
orig_score = {r["cidade"]: r["score"] for r in original}
ranking = sorted(novo, key=lambda x: -x["score"])
for i, r in enumerate(ranking, 1):
    r["posicao"] = i
    r["posicao_original"] = orig_pos[r["cidade"]]
    r["score_original"] = orig_score[r["cidade"]]
comparativo = sorted(atuais, key=lambda x: -x["score"])

print("Ranking das 17 candidatas restantes")
for r in ranking:
    print(f"{r['posicao']:2d} {r['cidade']}/{r['uf']} "
          f"score {r['score']:.1f} "
          f"(antes: pos {r['posicao_original']}, "
          f"score {r['score_original']:.1f})")
print("\nCidades atuais, apenas comparativo (mesma escala)")
for r in comparativo:
    acima = sum(1 for x in ranking if x["score"] > r["score"])
    print(f"{r['cidade']}/{r['uf']} score {r['score']:.1f} "
          f"ficaria entre a posicao {acima} e {acima + 1} das 17")
    print("   dimensoes: " + ", ".join(
        f"{k} {v:.1f}" for k, v in r["dimensoes"].items()))
print("\nDimensoes das 7 primeiras")
for r in ranking[:7]:
    print(f"{r['posicao']} {r['cidade']}: " + ", ".join(
        f"{k} {v:.1f}" for k, v in r["dimensoes"].items()))
print("\nMargens no topo")
for a, b in zip(ranking, ranking[1:7]):
    print(f"{a['cidade']} -> {b['cidade']}: "
          f"{a['score'] - b['score']:.1f} ponto")

resultado = {
    "ranking_17": ranking,
    "comparativo_atuais": comparativo,
    "excluidas": sorted(EXCLUIDAS),
    "nota": ("normalizacao min-max sobre as 17 candidatas "
             "restantes; cidades atuais projetadas na mesma "
             "escala, sem efeito classificatorio"),
}
(SAIDA / "resultado_diretoria.json").write_text(
    json.dumps(resultado, ensure_ascii=False, indent=2),
    encoding="utf-8")
