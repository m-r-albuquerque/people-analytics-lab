"""Fase 6 — regra de acesso por hierarquia do painel de metas.

Premissa de governança: cada papel gestor enxerga apenas a própria
unidade e a respectiva subárvore de subordinados, diretos e
indiretos. Unidade fora da subárvore não entra em nenhuma visão,
filtro, ranking ou download do painel — a restrição é aplicada na
base carregada, antes de qualquer renderização, e não apenas
escondida na interface.

O módulo é lógica pura sobre a tabela de estrutura (unidade_id,
unidade_pai_id), sem dependência de interface, para ser testável de
forma isolada:

    python python/testar_acesso_gestor.py

Em ambiente real, a identidade do papel gestor viria da autenticação
corporativa e o código da unidade gestora seria resolvido no
servidor; aqui, a seleção do papel simula esse vínculo. Dados 100%
sintéticos; papéis identificados por código, sem nomes de pessoas.
"""

ORDEM_NIVEL = {"Empresa": 0, "Diretoria": 1, "Área": 2, "Gerência": 3,
               "Coordenação": 4, "Equipe": 5}


class AcessoNegado(Exception):
    """Unidade fora da subárvore do papel gestor autenticado."""


def _validar_unidade(estrutura, unidade_id):
    if unidade_id not in set(estrutura["unidade_id"]):
        raise KeyError(f"unidade inexistente na estrutura: {unidade_id}")


def mapa_filhos(estrutura):
    """unidade_id -> lista de unidade_id subordinadas diretas."""
    filhos = {uid: [] for uid in estrutura["unidade_id"]}
    for _, linha in estrutura.iterrows():
        pai = linha["unidade_pai_id"]
        if isinstance(pai, str) and pai in filhos:
            filhos[pai].append(linha["unidade_id"])
    return filhos


def mapa_pai(estrutura):
    """unidade_id -> unidade_pai_id (None na raiz)."""
    return {linha["unidade_id"]: (linha["unidade_pai_id"]
                                  if isinstance(linha["unidade_pai_id"], str)
                                  else None)
            for _, linha in estrutura.iterrows()}


def subarvore(estrutura, unidade_id):
    """Conjunto com a unidade e todos os subordinados, diretos e
    indiretos. É o universo visível do papel gestor da unidade."""
    _validar_unidade(estrutura, unidade_id)
    filhos = mapa_filhos(estrutura)
    visiveis, pilha = set(), [unidade_id]
    while pilha:
        atual = pilha.pop()
        if atual not in visiveis:
            visiveis.add(atual)
            pilha.extend(filhos[atual])
    return visiveis


def subordinados_diretos(estrutura, unidade_id):
    _validar_unidade(estrutura, unidade_id)
    return mapa_filhos(estrutura)[unidade_id]


def descendentes(estrutura, unidade_id):
    """Subordinados diretos e indiretos, sem a própria unidade."""
    return subarvore(estrutura, unidade_id) - {unidade_id}


def pode_acessar(estrutura, gestor_id, alvo_id):
    """Verdadeiro somente se o alvo é a unidade do papel gestor ou
    está abaixo dela na hierarquia. Unidade pai, irmã ou de outra
    diretoria é negada; unidade inexistente também é negada."""
    if alvo_id not in set(estrutura["unidade_id"]):
        return False
    return alvo_id in subarvore(estrutura, gestor_id)


def exigir_acesso(estrutura, gestor_id, alvo_id):
    """Porta única de verificação: levanta AcessoNegado fora da
    subárvore. Toda tela individual passa por aqui antes de exibir
    metas, resultados ou bônus de uma unidade."""
    if not pode_acessar(estrutura, gestor_id, alvo_id):
        raise AcessoNegado(
            f"acesso negado: a unidade {alvo_id} está fora da subárvore "
            f"do papel gestor {gestor_id}")


def filtrar_visivel(base, estrutura, gestor_id, coluna="unidade_id"):
    """Restringe qualquer base do painel ao universo visível do papel
    gestor. Aplicado na carga, antes de filtros e agregações, de modo
    que nenhuma visão, ranking ou download contenha unidade fora da
    subárvore."""
    return base[base[coluna].isin(subarvore(estrutura, gestor_id))].copy()


def unidades_visiveis(estrutura, gestor_id):
    """Estrutura restrita à subárvore, ordenada por nível e nome,
    pronta para a árvore navegável do painel."""
    visiveis = filtrar_visivel(estrutura, estrutura, gestor_id)
    visiveis["_ordem"] = visiveis["nivel"].map(ORDEM_NIVEL)
    return (visiveis.sort_values(["_ordem", "unidade"])
            .drop(columns="_ordem").reset_index(drop=True))


def gestores_disponiveis(estrutura):
    """Unidades com papel gestor titular (empresa à coordenação),
    para a simulação de login. Equipes não têm titular nem metas
    próprias nesta fase e não autenticam."""
    gestores = estrutura[estrutura["titular_codigo"].notna()].copy()
    gestores["_ordem"] = gestores["nivel"].map(ORDEM_NIVEL)
    return (gestores.sort_values(["_ordem", "unidade"])
            .drop(columns="_ordem").reset_index(drop=True))


def caminho_relativo(estrutura, gestor_id, alvo_id):
    """Caminho da unidade do papel gestor até o alvo, inclusive.
    Não expõe ancestrais acima do papel gestor. Levanta AcessoNegado
    se o alvo estiver fora da subárvore."""
    exigir_acesso(estrutura, gestor_id, alvo_id)
    pai = mapa_pai(estrutura)
    caminho, atual = [], alvo_id
    while atual != gestor_id:
        caminho.append(atual)
        atual = pai[atual]
    caminho.append(gestor_id)
    return list(reversed(caminho))


def profundidade_relativa(estrutura, gestor_id, alvo_id):
    """Distância hierárquica do alvo em relação ao papel gestor
    (0 = própria unidade), para indentação da árvore navegável."""
    return len(caminho_relativo(estrutura, gestor_id, alvo_id)) - 1
