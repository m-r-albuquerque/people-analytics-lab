"""Fase 6 — testes da regra de acesso por hierarquia.

Cobrem o permitido e o negado: própria unidade, subordinado direto e
indireto, unidade pai, unidade irmã, outra diretoria, unidade
inexistente e o filtro aplicado às bases do painel.

Rodar da raiz do projeto, após o pipeline:
    python python/testar_acesso_gestor.py
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from acesso_hierarquia import (  # noqa: E402
    AcessoNegado, caminho_relativo, descendentes, exigir_acesso,
    filtrar_visivel, gestores_disponiveis, pode_acessar, subarvore,
    subordinados_diretos, unidades_visiveis)

RAIZ = Path(__file__).resolve().parent.parent


def carregar():
    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    fechamento = pd.read_csv(RAIZ / "dados" / "fechamento_bonus.csv")
    return estrutura, fechamento


def testar_permitido(estrutura):
    # raiz enxerga a estrutura inteira
    assert subarvore(estrutura, "EMP") == set(estrutura["unidade_id"])
    # própria unidade, subordinado direto e indireto
    assert pode_acessar(estrutura, "ATE-NAT", "ATE-NAT")
    assert pode_acessar(estrutura, "ATE-NAT", "ATE-NAT-C1")
    assert pode_acessar(estrutura, "ATE-NAT", "ATE-NAT-C1-E1")  # equipe
    assert pode_acessar(estrutura, "DOP", "ATE-NAT-C1")  # indireto
    exigir_acesso(estrutura, "ATE", "ATE-SAO-C1")  # não levanta
    # caminho relativo começa no papel gestor, sem ancestrais acima
    assert caminho_relativo(estrutura, "ATE-NAT", "ATE-NAT-C1-E1") == [
        "ATE-NAT", "ATE-NAT-C1", "ATE-NAT-C1-E1"]


def testar_negado(estrutura):
    # unidade pai, irmã, outra área e outra diretoria são negadas
    assert not pode_acessar(estrutura, "ATE-NAT", "ATE")
    assert not pode_acessar(estrutura, "ATE-NAT", "ATE-SAO")
    assert not pode_acessar(estrutura, "ATE-NAT", "EMP")
    assert not pode_acessar(estrutura, "DOP", "DCO")
    assert not pode_acessar(estrutura, "ATE-NAT-C1", "ATE-NAT-C2")
    # unidade inexistente é negada, sem vazar existência
    assert not pode_acessar(estrutura, "ATE-NAT", "XXX-999")
    for gestor, alvo in [("ATE-NAT", "ATE-SAO"), ("DOP", "DCO"),
                         ("ATE-NAT-C1", "ATE-NAT")]:
        try:
            exigir_acesso(estrutura, gestor, alvo)
        except AcessoNegado:
            pass
        else:
            raise AssertionError(f"acesso deveria ser negado: {gestor} -> {alvo}")


def testar_filtro_das_bases(estrutura, fechamento):
    # o filtro na carga restringe o fechamento à subárvore
    visivel = filtrar_visivel(fechamento, estrutura, "ATE-NAT")
    assert set(visivel["unidade_id"]) <= subarvore(estrutura, "ATE-NAT")
    assert "ATE-SAO" not in set(visivel["unidade_id"])
    # coordenação enxerga só a própria linha de fechamento
    coord = filtrar_visivel(fechamento, estrutura, "ATE-NAT-C1")
    assert list(coord["unidade_id"]) == ["ATE-NAT-C1"]
    # raiz enxerga o fechamento inteiro
    assert len(filtrar_visivel(fechamento, estrutura, "EMP")) == len(fechamento)
    # árvore visível e contagens consistentes
    arvore = unidades_visiveis(estrutura, "ATE-NAT")
    assert len(arvore) == len(subarvore(estrutura, "ATE-NAT"))
    assert len(descendentes(estrutura, "ATE-NAT")) == len(arvore) - 1
    diretos = subordinados_diretos(estrutura, "ATE-NAT")
    assert set(diretos) <= descendentes(estrutura, "ATE-NAT")
    assert all(estrutura.set_index("unidade_id").loc[d, "nivel"] == "Coordenação"
               for d in diretos)


def testar_gestores(estrutura):
    gestores = gestores_disponiveis(estrutura)
    # autenticam empresa à coordenação; equipe não autentica
    assert set(gestores["nivel"]) == {"Empresa", "Diretoria", "Área",
                                      "Gerência", "Coordenação"}
    assert gestores["titular_codigo"].notna().all()


if __name__ == "__main__":
    estrutura, fechamento = carregar()
    testar_permitido(estrutura)
    testar_negado(estrutura)
    testar_filtro_das_bases(estrutura, fechamento)
    testar_gestores(estrutura)
    print("testes de acesso por hierarquia: permitido (própria unidade, "
          "subordinado direto e indireto) e negado (pai, irmã, outra "
          "diretoria, inexistente) aprovados")
