"""Gera base sintética de respondentes de pesquisa de clima.

Dados 100% fictícios, com seed fixa para reprodutibilidade.
Saída: dados/respondentes.csv
"""
import csv
import random
from pathlib import Path

random.seed(42)

CAMPI = ["Natal", "São Paulo", "Curitiba", "Belo Horizonte"]
OPERACOES = ["Atendimento", "Suporte técnico", "Vendas", "Back office"]
MODOS = ["presencial", "remoto", "híbrido"]
BLOCOS = ["lideranca", "reconhecimento", "desenvolvimento", "bem_estar", "pertencimento"]

N = 6000


def resposta_likert(media):
    valor = round(random.gauss(media, 0.9))
    return max(1, min(5, valor))


def main():
    linhas = []
    for i in range(1, N + 1):
        campus = random.choices(CAMPI, weights=[35, 30, 20, 15])[0]
        modo = random.choices(MODOS, weights=[45, 35, 20])[0]
        # Efeitos plantados: remoto tende a avaliar melhor bem-estar;
        # campus menor tende a avaliar melhor pertencimento.
        base = 3.6 + (0.3 if modo == "remoto" else 0) + (0.2 if campus == "Belo Horizonte" else 0)
        linha = {
            "id_respondente": f"R{i:05d}",
            "campus": campus,
            "operacao": random.choice(OPERACOES),
            "modo_trabalho": modo,
            "tempo_casa_meses": random.randint(1, 120),
        }
        for bloco in BLOCOS:
            linha[f"nota_{bloco}"] = resposta_likert(base)
        linhas.append(linha)

    destino = Path(__file__).parent.parent / "dados" / "respondentes.csv"
    destino.parent.mkdir(exist_ok=True)
    with destino.open("w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        escritor.writeheader()
        escritor.writerows(linhas)
    print(f"{len(linhas)} respondentes gerados em {destino}")


if __name__ == "__main__":
    main()
