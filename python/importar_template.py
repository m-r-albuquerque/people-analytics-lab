"""Fase 6 — importação automatizada do template de metas preenchido.

Lê o template compartilhado e preenchido, valida cada linha contra a
estrutura e o catálogo de metas, incorpora resultados automatizados de
arquivo de sistema fonte quando informado e consolida a base única do
fechamento:

- dados/metas_consolidadas.csv: metas quantitativas e itens
  qualitativos em formato longo, com origem de cada resultado;
- dados/relatorio_importacao.md: contagens, ajustes manuais aceitos e
  erros encontrados, linha a linha.

Validações: identificadores existentes, ausência de duplicidade, pesos
somando 100% por unidade, resultados não negativos, ajuste manual com
justificativa, nota qualitativa de 1 a 5 com evidência, papel avaliador
e data. Erro em qualquer linha interrompe a consolidação e o relatório
nomeia cada problema; não há consolidação parcial silenciosa.

Uso:
    python python/importar_template.py template/template_metas_exemplo.xlsx
    python python/importar_template.py template/template_metas.xlsx \
        --resultados dados/resultados_automatizados.csv
"""
import argparse
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent


def ler_template(caminho):
    quant = pd.read_excel(caminho, sheet_name="Metas_quantitativas")
    quali = pd.read_excel(caminho, sheet_name="Itens_qualitativos")
    return quant, quali


def validar(quant, quali, estrutura, metas, resultados_sistema):
    erros = []
    unidades_validas = set(estrutura["unidade_id"])
    pares_validos = set(zip(metas["unidade_id"], metas["meta_id"]))
    for nome_aba, base in [("Metas_quantitativas", quant),
                           ("Itens_qualitativos", quali)]:
        duplicados = base.duplicated(subset=["unidade_id", "meta_id"],
                                     keep=False)
        for _, linha in base[duplicados].iterrows():
            erros.append(f"{nome_aba}: duplicidade em "
                         f"{linha['unidade_id']} × {linha['meta_id']}")
        for _, linha in base.iterrows():
            par = (linha["unidade_id"], linha["meta_id"])
            if linha["unidade_id"] not in unidades_validas:
                erros.append(f"{nome_aba}: unidade inexistente {par[0]}")
            elif par not in pares_validos:
                erros.append(f"{nome_aba}: meta fora da cascata {par[0]} × {par[1]}")
    soma_pesos = (pd.concat([quant[["unidade_id", "peso_pct"]],
                             quali[["unidade_id", "peso_pct"]]])
                  .groupby("unidade_id")["peso_pct"].sum())
    for unidade, soma in soma_pesos.items():
        if not 99.5 <= soma <= 100.5:
            erros.append(f"pesos de {unidade} somam {soma:.2f}%, fora de 100%")
    for _, linha in quant.iterrows():
        par = f"{linha['unidade_id']} × {linha['meta_id']}"
        for campo in ["resultado_sistema", "resultado_manual"]:
            valor = linha.get(campo)
            if pd.notna(valor) and float(valor) < 0:
                erros.append(f"Metas_quantitativas: {campo} negativo em {par}")
        if pd.notna(linha.get("resultado_manual")) and (
                pd.isna(linha.get("justificativa_ajuste"))
                or not str(linha["justificativa_ajuste"]).strip()):
            erros.append(f"Metas_quantitativas: ajuste manual sem "
                         f"justificativa em {par}")
        tem_sistema = pd.notna(linha.get("resultado_sistema")) or (
            resultados_sistema is not None
            and (linha["unidade_id"], linha["meta_id"]) in resultados_sistema)
        if not tem_sistema and pd.isna(linha.get("resultado_manual")):
            erros.append(f"Metas_quantitativas: resultado ausente em {par}")
    for _, linha in quali.iterrows():
        par = f"{linha['unidade_id']} × {linha['meta_id']}"
        nota = linha.get("nota_1_a_5")
        if pd.isna(nota):
            continue  # avaliação pendente é estado válido; o motor retém
        if not float(nota).is_integer() or not 1 <= nota <= 5:
            erros.append(f"Itens_qualitativos: nota fora de 1 a 5 em {par}")
        for campo in ["evidencia", "avaliador_papel", "data_avaliacao"]:
            valor = linha.get(campo)
            if pd.isna(valor) or not str(valor).strip():
                erros.append(f"Itens_qualitativos: {campo} ausente com nota "
                             f"preenchida em {par}")
    return erros


def consolidar(quant, quali, estrutura, metas, resultados_sistema):
    info = estrutura.set_index("unidade_id")
    catalogo = metas.set_index(["unidade_id", "meta_id"])
    linhas = []
    ajustes = 0
    for _, linha in quant.iterrows():
        chave = (linha["unidade_id"], linha["meta_id"])
        referencia = catalogo.loc[chave]
        unidade = info.loc[linha["unidade_id"]]
        resultado_sistema = linha.get("resultado_sistema")
        if resultados_sistema is not None and chave in resultados_sistema:
            resultado_sistema = resultados_sistema[chave]
        if pd.notna(linha.get("resultado_manual")):
            resultado = float(linha["resultado_manual"])
            origem = "manual (ajuste justificado)"
            ajustes += 1
        else:
            resultado = float(resultado_sistema)
            origem = "sistema fonte"
        linhas.append({
            "unidade_id": linha["unidade_id"], "unidade": unidade["unidade"],
            "nivel": unidade["nivel"], "diretoria": unidade["diretoria"],
            "area": unidade["area"], "campus": unidade["campus"],
            "meta_id": linha["meta_id"], "meta_nome": referencia["meta_nome"],
            "tipo": "quantitativa", "fonte": referencia["fonte"],
            "unidade_medida": referencia["unidade_medida"],
            "direcao": referencia["direcao"], "peso_pct": linha["peso_pct"],
            "meta": linha["meta"], "resultado": resultado,
            "nota_qualitativa": None, "evidencia": None,
            "origem_resultado": origem,
            "status_revisao": linha.get("status_revisao"),
        })
    for _, linha in quali.iterrows():
        chave = (linha["unidade_id"], linha["meta_id"])
        referencia = catalogo.loc[chave]
        unidade = info.loc[linha["unidade_id"]]
        linhas.append({
            "unidade_id": linha["unidade_id"], "unidade": unidade["unidade"],
            "nivel": unidade["nivel"], "diretoria": unidade["diretoria"],
            "area": unidade["area"], "campus": unidade["campus"],
            "meta_id": linha["meta_id"], "meta_nome": referencia["meta_nome"],
            "tipo": "qualitativa", "fonte": referencia["fonte"],
            "unidade_medida": referencia["unidade_medida"],
            "direcao": referencia["direcao"], "peso_pct": linha["peso_pct"],
            "meta": referencia["meta"], "resultado": None,
            "nota_qualitativa": linha.get("nota_1_a_5"),
            "evidencia": linha.get("evidencia"),
            "origem_resultado": "avaliação manual",
            "status_revisao": "Avaliado" if pd.notna(linha.get("nota_1_a_5"))
                             else "Pendente",
        })
    return pd.DataFrame(linhas), ajustes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", help="caminho do template preenchido")
    parser.add_argument("--resultados", default=None,
                        help="CSV de resultados automatizados do sistema fonte")
    args = parser.parse_args()

    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    metas = pd.read_csv(RAIZ / "dados" / "metas.csv")
    quant, quali = ler_template(args.template)
    resultados_sistema = None
    if args.resultados:
        base = pd.read_csv(args.resultados)
        resultados_sistema = {(l["unidade_id"], l["meta_id"]): l["resultado"]
                              for _, l in base.iterrows()}
    erros = validar(quant, quali, estrutura, metas, resultados_sistema)
    if erros:
        relatorio = ("# Relatório de importação\n\nImportação interrompida: "
                     f"{len(erros)} erro(s) de validação.\n\n"
                     + "\n".join(f"- {erro}" for erro in erros) + "\n")
        (RAIZ / "dados" / "relatorio_importacao.md").write_text(
            relatorio, encoding="utf-8")
        print(relatorio)
        sys.exit(1)
    consolidada, ajustes = consolidar(quant, quali, estrutura, metas,
                                      resultados_sistema)
    consolidada.to_csv(RAIZ / "dados" / "metas_consolidadas.csv", index=False)
    pendentes = int((consolidada["status_revisao"] == "Pendente").sum())
    relatorio = f"""# Relatório de importação

- Template importado: {Path(args.template).name}
- Resultados automatizados incorporados: {"sim" if resultados_sistema else "não"}
- Linhas consolidadas: {len(consolidada)} \
({(consolidada['tipo'] == 'quantitativa').sum()} quantitativas, \
{(consolidada['tipo'] == 'qualitativa').sum()} qualitativas)
- Ajustes manuais aceitos, com justificativa: {ajustes}
- Itens qualitativos pendentes de avaliação: {pendentes}
- Erros de validação: 0

Base consolidada em dados/metas_consolidadas.csv, pronta para o motor
de metas e bônus.
"""
    (RAIZ / "dados" / "relatorio_importacao.md").write_text(
        relatorio, encoding="utf-8")
    print(relatorio)


if __name__ == "__main__":
    main()
