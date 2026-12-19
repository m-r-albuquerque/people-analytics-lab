"""Gera a base das 20 cidades candidatas de expansão (fase 5).

Seleção estratificada por região, entre capitais e polos
interioranos com ao menos 400 mil habitantes, fora dos campi
atuais (Natal, São Paulo, Curitiba e Belo Horizonte) e das
respectivas regiões metropolitanas.

População: dado real, Estimativas da População do IBGE, com
data de referência em 1º de julho de 2025.
Fonte: https://www.gov.br/cidades/pt-br/novo-pac-selecoes-2025/pop2025_20260113_ibge.pdf

Demais variáveis: sintéticas rotuladas, geradas com semente
fixa 42, sem correspondência com fatos das cidades reais.
Servem apenas ao exercício de scoring da empresa fictícia.

Estrutura de variáveis, por dimensão, com peso (1 a 8) e
direção declarados para a etapa de scoring:

Labor Workforce
- populacao (real): entra em log, peso 3, maior/melhor (ver metodologia)
- faixa_18_35_pct_sintetico: peso 7, maior/melhor
- escolaridade_media_anos_sintetico: peso 6, maior/melhor
- universidades_sintetico (fator acelerador): peso 5, maior/melhor
- nivel_ingles_pct_sintetico: peso 4, maior/melhor
- concorrencia_empresas_sintetico: peso 6, menor/melhor

Structure
- imoveis_disponiveis_sintetico: peso 6, maior/melhor
- preco_m2_sintetico: peso 7, menor/melhor
- criminalidade_taxa_100k_sintetico: peso 5, menor/melhor
- grandes_empresas_sintetico: peso 3, maior/melhor

Incentives
- incentivos_fiscais_indice_sintetico: peso 7, maior/melhor
- estabilidade_institucional_indice_sintetico: peso 5, maior/melhor
- processos_trabalhistas_taxa_sintetico: peso 4, menor/melhor
- forca_sindical_indice_sintetico: peso 3, menor/melhor

Services
- voos_semanais_sintetico: peso 4, maior/melhor
- horas_voo_sao_paulo_sintetico: peso 4, menor/melhor

Fatores aceleradores ligados a agentes já contratados na
cidade (quantidade, absenteísmo e attrition) entram como
desenho documentado, não como dado, pois não há contratados
nas cidades candidatas da empresa fictícia.
"""
import csv
import math
import random
from pathlib import Path

random.seed(42)

CAMPI_ATUAIS = {"Natal", "São Paulo", "Curitiba", "Belo Horizonte"}
POPULACAO_MINIMA = 400_000
FONTE_POPULACAO = (
    "IBGE, Estimativas da População, referência 1º/7/2025: "
    "https://www.gov.br/cidades/pt-br/novo-pac-selecoes-2025/"
    "pop2025_20260113_ibge.pdf"
)
ANO_POPULACAO = 2025

# (cidade, uf, região, população estimada IBGE 2025)
CANDIDATAS = [
    ("Manaus", "AM", "Norte", 2_303_732),
    ("Belém", "PA", "Norte", 1_397_315),
    ("Fortaleza", "CE", "Nordeste", 2_578_483),
    ("Salvador", "BA", "Nordeste", 2_564_204),
    ("Recife", "PE", "Nordeste", 1_588_376),
    ("São Luís", "MA", "Nordeste", 1_089_215),
    ("Maceió", "AL", "Nordeste", 994_952),
    ("Teresina", "PI", "Nordeste", 905_692),
    ("João Pessoa", "PB", "Nordeste", 897_633),
    ("Aracaju", "SE", "Nordeste", 630_932),
    ("Brasília", "DF", "Centro-Oeste", 2_996_899),
    ("Goiânia", "GO", "Centro-Oeste", 1_503_256),
    ("Campo Grande", "MS", "Centro-Oeste", 962_883),
    ("Cuiabá", "MT", "Centro-Oeste", 691_875),
    ("Rio de Janeiro", "RJ", "Sudeste", 6_730_729),
    ("Campinas", "SP", "Sudeste", 1_187_974),
    ("Uberlândia", "MG", "Sudeste", 761_835),
    ("Porto Alegre", "RS", "Sul", 1_388_794),
    ("Joinville", "SC", "Sul", 664_541),
    ("Florianópolis", "SC", "Sul", 587_486),
]


def limitado(valor, minimo, maximo):
    return max(minimo, min(maximo, valor))


linhas = []
for cidade, uf, regiao, populacao in CANDIDATAS:
    # escala sintética apenas para contagens plausíveis no exercício
    escala = math.log10(populacao / POPULACAO_MINIMA)  # 0 a ~1,23
    linhas.append({
        "cidade": cidade,
        "uf": uf,
        "regiao": regiao,
        "populacao": populacao,
        "fonte_populacao": FONTE_POPULACAO,
        "ano_referencia_populacao": ANO_POPULACAO,
        # Labor Workforce (sintético)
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
        # Structure (sintético)
        "imoveis_disponiveis_sintetico": max(
            1, round(random.gauss(10 + 18 * escala, 6))),
        "preco_m2_sintetico": round(
            limitado(random.gauss(55, 18), 25, 110), 2),
        "criminalidade_taxa_100k_sintetico": round(
            limitado(random.gauss(32, 11), 12, 60), 1),
        "grandes_empresas_sintetico": max(
            1, round(random.gauss(25 + 90 * escala, 20))),
        # Incentives (sintético, índices de 0 a 10)
        "incentivos_fiscais_indice_sintetico": round(
            limitado(random.gauss(5.5, 1.8), 1, 10), 1),
        "estabilidade_institucional_indice_sintetico": round(
            limitado(random.gauss(6, 1.5), 2, 10), 1),
        "processos_trabalhistas_taxa_sintetico": round(
            limitado(random.gauss(14, 4.5), 5, 28), 1),
        "forca_sindical_indice_sintetico": round(
            limitado(random.gauss(5, 1.7), 1, 10), 1),
        # Services (sintético)
        "voos_semanais_sintetico": max(
            7, round(random.gauss(60 + 220 * escala, 45))),
        "horas_voo_sao_paulo_sintetico": round(
            limitado(random.uniform(0.8, 4.2), 0.8, 4.2), 1),
        "natureza_variaveis": (
            "populacao real (IBGE 2025); demais variaveis "
            "sinteticas rotuladas, semente 42"
        ),
    })

# Conferências do desenho da fase 5
assert len(linhas) == 20, "a base deve ter exatamente 20 candidatas"
assert all(l["populacao"] >= POPULACAO_MINIMA for l in linhas), \
    "todas as candidatas devem ter ao menos 400 mil habitantes"
assert not any(l["cidade"] in CAMPI_ATUAIS for l in linhas), \
    "nenhuma candidata pode ser campus atual"
assert len({l["cidade"] for l in linhas}) == 20, "cidades repetidas"

destino = Path(__file__).resolve().parent.parent / "dados" / "candidatas.csv"
destino.parent.mkdir(parents=True, exist_ok=True)
with destino.open("w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
    escritor.writeheader()
    escritor.writerows(linhas)

menor = min(linhas, key=lambda l: l["populacao"])
print(f"{len(linhas)} cidades candidatas geradas em {destino}")
pop_menor = f"{menor['populacao']:,}".replace(",", ".")
print(f"Menor população: {menor['cidade']} ({menor['uf']}), "
      f"{pop_menor} habitantes")
print("Conferência: todas com ao menos 400 mil habitantes e "
      "nenhuma é campus atual.")
