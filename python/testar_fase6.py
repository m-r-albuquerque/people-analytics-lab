"""Fase 6 — testes das regras do motor e da importação.

Rodar da raiz do projeto, após o pipeline:
    python python/testar_fase6.py
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from importar_template import validar  # noqa: E402
from motor_metas_bonus import (alcance_quantitativo, fechar,  # noqa: E402
                               fator_pagamento)

RAIZ = Path(__file__).resolve().parent.parent


def testar_curva_e_direcao():
    assert abs(alcance_quantitativo(100, 110, "maior_melhor") - 110) < 1e-9
    assert abs(alcance_quantitativo(20, 25, "menor_melhor") - 80) < 1e-9
    assert fator_pagamento(79.9) == 0.0
    assert abs(fator_pagamento(80) - 0.40) < 1e-9
    assert abs(fator_pagamento(90) - 0.70) < 1e-9
    assert abs(fator_pagamento(100) - 1.00) < 1e-9
    assert abs(fator_pagamento(130) - 1.30) < 1e-9
    assert abs(fator_pagamento(180) - 1.30) < 1e-9


def testar_fechamento():
    consolidadas = pd.read_csv(RAIZ / "dados" / "metas_consolidadas.csv")
    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    _, fechamento, alcance_empresa = fechar(consolidadas, estrutura)
    assert 0 < alcance_empresa < 130
    elegiveis = fechamento[fechamento["bonus_calculado_sintetico"].notna()]
    assert (elegiveis["fator_final"] <= 1.30).all()
    assert (elegiveis["fator_final"] <= elegiveis["fator_bruto"] + 1e-9).all()
    com_trava = elegiveis[elegiveis["travas_aplicadas"] != "—"]
    assert (com_trava["fator_final"] < com_trava["fator_bruto"]).all()
    # avaliação qualitativa removida retém o bônus da unidade
    adulterada = consolidadas.copy()
    mascara = ((adulterada["unidade_id"] == "ATE-NAT")
               & (adulterada["tipo"] == "qualitativa"))
    adulterada.loc[mascara, "nota_qualitativa"] = None
    _, fechamento2, _ = fechar(adulterada, estrutura)
    linha = fechamento2[fechamento2["unidade_id"] == "ATE-NAT"].iloc[0]
    assert linha["fator_final"] == 0 and "pendente" in linha["status"]


def testar_validacao_importacao():
    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    metas = pd.read_csv(RAIZ / "dados" / "metas.csv")
    quant = pd.read_excel(RAIZ / "template" / "template_metas_exemplo.xlsx",
                          sheet_name="Metas_quantitativas")
    quali = pd.read_excel(RAIZ / "template" / "template_metas_exemplo.xlsx",
                          sheet_name="Itens_qualitativos")
    assert validar(quant, quali, estrutura, metas, None) == []
    sem_justificativa = quant.copy()
    sem_justificativa.loc[0, "resultado_manual"] = 1.0
    sem_justificativa.loc[0, "justificativa_ajuste"] = None
    erros = validar(sem_justificativa, quali, estrutura, metas, None)
    assert any("sem justificativa" in erro for erro in erros)
    sem_evidencia = quali.copy()
    sem_evidencia.loc[0, "evidencia"] = None
    erros = validar(quant, sem_evidencia, estrutura, metas, None)
    assert any("evidencia ausente" in erro for erro in erros)
    duplicada = pd.concat([quant, quant.head(1)], ignore_index=True)
    erros = validar(duplicada, quali, estrutura, metas, None)
    assert any("duplicidade" in erro for erro in erros)


if __name__ == "__main__":
    testar_curva_e_direcao()
    testar_fechamento()
    testar_validacao_importacao()
    print("testes da fase 6: curva, direção, travas, retenção e "
          "validação de importação aprovados")
