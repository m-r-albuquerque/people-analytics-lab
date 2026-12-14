"""Gera base sintética de admissões da empresa fictícia (fase 2).

Mesmos campi, operações e modos de trabalho da fase 1.
Efeitos plantados: saída precoce maior no presencial e em Natal;
salário de entrada menor aumenta saída até 90 dias.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)

CAMPI = ["Natal", "São Paulo", "Curitiba", "Belo Horizonte"]
OPERACOES = ["Atendimento", "Vendas", "Suporte técnico", "Backoffice"]
MODOS = ["Presencial", "Híbrido", "Remoto"]
ESCOLARIDADES = ["Ensino médio", "Superior incompleto", "Superior completo"]

N = 8000
INICIO = date(2023, 1, 1)
FIM = date(2025, 12, 31)

linhas = []
for i in range(1, N + 1):
    campus = random.choices(CAMPI, weights=[35, 30, 20, 15])[0]
    operacao = random.choice(OPERACOES)
    modo = random.choices(MODOS, weights=[50, 30, 20])[0]
    escolaridade = random.choices(ESCOLARIDADES, weights=[55, 25, 20])[0]
    salario = round(random.gauss(2200, 450), 2)
    salario = max(1500.0, salario)
    admissao = INICIO + timedelta(days=random.randint(0, (FIM - INICIO).days))

    # risco de saída precoce (efeitos plantados)
    risco = 0.22
    if modo == "Presencial":
        risco += 0.10
    if campus == "Natal":
        risco += 0.06
    if salario < 1900:
        risco += 0.08
    if escolaridade == "Superior completo":
        risco -= 0.04

    desligamento = ""
    if random.random() < risco:
        dias = random.choices([15, 45, 75, 150, 300], weights=[25, 30, 25, 12, 8])[0]
        dias += random.randint(-7, 7)
        data_saida = admissao + timedelta(days=max(3, dias))
        if data_saida <= FIM:
            desligamento = data_saida.isoformat()

    linhas.append({
        "id_funcionario": i,
        "data_admissao": admissao.isoformat(),
        "data_desligamento": desligamento,
        "campus": campus,
        "operacao": operacao,
        "modo_trabalho": modo,
        "escolaridade": escolaridade,
        "salario_entrada": f"{salario:.2f}",
    })

destino = Path(__file__).resolve().parent.parent / "dados" / "admissoes.csv"
destino.parent.mkdir(parents=True, exist_ok=True)
with destino.open("w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
    escritor.writeheader()
    escritor.writerows(linhas)

print(f"{len(linhas)} admissões geradas em {destino}")
