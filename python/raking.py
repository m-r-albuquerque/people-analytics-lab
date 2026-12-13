"""Raking: pondera respondentes para reproduzir a composição conhecida
da população por campus e modo de trabalho.

População-alvo fictícia: campi iguais em tamanho e metade presencial.
Na amostra, Natal respondeu mais e remoto respondeu mais; o peso corrige.
"""
import csv
from collections import Counter
from pathlib import Path

ALVO_CAMPUS = {"Natal": 0.25, "São Paulo": 0.25, "Curitiba": 0.25, "Belo Horizonte": 0.25}
ALVO_MODO = {"presencial": 0.50, "remoto": 0.30, "híbrido": 0.20}


def main():
    caminho = Path(__file__).parent.parent / "dados" / "respondentes.csv"
    with caminho.open(encoding="utf-8") as f:
        linhas = list(csv.DictReader(f))
    pesos = [1.0] * len(linhas)

    for iteracao in range(20):
        for campo, alvo in (("campus", ALVO_CAMPUS), ("modo_trabalho", ALVO_MODO)):
            total = sum(pesos)
            atual = Counter()
            for linha, peso in zip(linhas, pesos):
                atual[linha[campo]] += peso
            for i, linha in enumerate(linhas):
                proporcao = atual[linha[campo]] / total
                pesos[i] *= alvo[linha[campo]] / proporcao

    print(f"Peso mínimo: {min(pesos):.2f} | máximo: {max(pesos):.2f} | média: {sum(pesos)/len(pesos):.2f}")
    for campo, alvo in (("campus", ALVO_CAMPUS), ("modo_trabalho", ALVO_MODO)):
        total = sum(pesos)
        atual = Counter()
        for linha, peso in zip(linhas, pesos):
            atual[linha[campo]] += peso
        print(campo, {k: round(v / total, 3) for k, v in sorted(atual.items())}, "alvo", alvo)


if __name__ == "__main__":
    main()
