"""Fase 6 — template de metas para compartilhamento e preenchimento.

Gera template/template_metas.xlsx a partir de dados/estrutura.csv,
dados/metas.csv e dados/resultados_automatizados.csv:

- Instruções: finalidade, fluxo do ciclo, legenda de cores e regras;
- Estrutura: hierarquia de referência, somente leitura;
- Metas_quantitativas: metas em cascata com resultado importado dos
  sistemas fonte (somente leitura), campo manual de ajuste com
  justificativa obrigatória quando usado e resultado final por fórmula;
- Itens_qualitativos: itens de avaliação manual, com nota de 1 a 5,
  evidência, papel avaliador e data — campos de preenchimento à mão;
- Dicionário: definição de cada coluna e de cada regra do ciclo.

Células de referência são protegidas; células de preenchimento ficam
desbloqueadas e coloridas. A proteção não tem senha: organiza o
preenchimento, não substitui controle de acesso ao arquivo.

Uso:
    python python/gerar_template.py            # template para o ciclo
    python python/gerar_template.py --exemplo  # exemplo preenchido,
        com avaliações qualitativas sintéticas e um ajuste manual,
        para exercitar a importação de ponta a ponta
"""
import sys
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.protection import SheetProtection

RAIZ = Path(__file__).resolve().parent.parent
NAVY = "0B1220"
NAVY_CARD = "111C30"
GOLD = "C9A227"
BRANCO = "F2F5FA"
AMARELO_MANUAL = "FFF2CC"     # preenchimento manual
LARANJA_QUALI = "FCE4D6"      # avaliação qualitativa manual
AZUL_SISTEMA = "DDEBF7"       # importado de sistema fonte
CINZA_REF = "E7EAF0"          # referência somente leitura
VERDE_OK = "E2EFDA"
VERMELHO_ALERTA = "FCE4EC"
BORDA = Border(*[Side(style="thin", color="B8C2D4")] * 4)
FONTE_CAB = Font(name="Calibri", size=11, bold=True, color=BRANCO)
FONTE = Font(name="Calibri", size=11, color="1A2433")
FONTE_TITULO = Font(name="Calibri", size=16, bold=True, color=NAVY)
FONTE_SUB = Font(name="Calibri", size=11, color="40506B")


def cabecalho(ws, colunas, larguras, linha=1):
    for i, (coluna, largura) in enumerate(zip(colunas, larguras), start=1):
        celula = ws.cell(row=linha, column=i, value=coluna)
        celula.font = FONTE_CAB
        celula.fill = PatternFill("solid", fgColor=NAVY)
        celula.alignment = Alignment(horizontal="center", vertical="center",
                                     wrap_text=True)
        celula.border = BORDA
        ws.column_dimensions[get_column_letter(i)].width = largura
    ws.row_dimensions[linha].height = 34
    ws.freeze_panes = ws.cell(row=linha + 1, column=1).coordinate
    ws.auto_filter.ref = (f"A{linha}:"
                          f"{get_column_letter(len(colunas))}{linha}")
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.print_title_rows = f"{linha}:{linha}"


def escrever_linha(ws, linha, valores, preenchimentos=None, desbloqueadas=()):
    for i, valor in enumerate(valores, start=1):
        celula = ws.cell(row=linha, column=i, value=valor)
        celula.font = FONTE
        celula.border = BORDA
        celula.alignment = Alignment(vertical="center", wrap_text=True)
        if preenchimentos and preenchimentos[i - 1]:
            celula.fill = PatternFill("solid", fgColor=preenchimentos[i - 1])
        celula.protection = Protection(locked=i not in desbloqueadas)


def proteger(ws):
    ws.protection = SheetProtection(sheet=True)


def aba_instrucoes(wb):
    ws = wb.active
    ws.title = "Instruções"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "portrait"
    ws.page_setup.fitToWidth = 1
    ws.column_dimensions["A"].width = 92
    textos = [
        ("Template de metas e resultados — ciclo anual", FONTE_TITULO, 26),
        ("Empresa fictícia · dados sintéticos · fase 6 do people-analytics-lab",
         FONTE_SUB, 20),
        ("", FONTE, 12),
        ("Finalidade", Font(name="Calibri", size=13, bold=True, color=NAVY), 22),
        ("Consolidar, em um único arquivo compartilhável, as metas em cascata de "
         "todas as unidades, os resultados quantitativos importados dos sistemas "
         "fonte e a avaliação manual dos itens qualitativos. O arquivo preenchido "
         "é lido pela importação automatizada, que valida e consolida a base do "
         "fechamento de bônus.", FONTE, 42),
        ("Fluxo do ciclo", Font(name="Calibri", size=13, bold=True, color=NAVY), 22),
        ("1. Metas são geradas em cascata e distribuídas neste template.\n"
         "2. Resultados quantitativos chegam dos sistemas fonte na coluna azul, "
         "somente leitura.\n"
         "3. Ajuste manual de resultado quantitativo é exceção: preencher a coluna "
         "amarela e justificar; o resultado final passa a ser o ajuste.\n"
         "4. Itens qualitativos são avaliados à mão na aba própria, com nota de 1 a 5 "
         "e evidência registrada.\n"
         "5. O arquivo retorna para importação automatizada, validação e fechamento.",
         FONTE, 86),
        ("Legenda de cores", Font(name="Calibri", size=13, bold=True, color=NAVY), 22),
        ("Azul: importado de sistema fonte, somente leitura.  "
         "Amarelo: preenchimento manual de exceção.  "
         "Laranja: avaliação qualitativa manual.  "
         "Cinza: referência somente leitura.  "
         "Branco com fórmula: calculado, não editar.", FONTE, 42),
        ("Regras que a importação valida", Font(name="Calibri", size=13, bold=True, color=NAVY), 22),
        ("Identificadores de unidade e meta existentes e sem duplicidade; pesos "
         "somando 100% por unidade; resultados não negativos; ajuste manual sempre "
         "com justificativa; nota qualitativa entre 1 e 5 sempre com evidência, "
         "papel avaliador e data. Linha fora da regra volta em relatório de "
         "importação, sem consolidação parcial silenciosa.", FONTE, 58),
    ]
    linha = 1
    for texto, fonte, altura in textos:
        celula = ws.cell(row=linha, column=1, value=texto)
        celula.font = fonte
        celula.alignment = Alignment(wrap_text=True, vertical="center")
        ws.row_dimensions[linha].height = altura
        linha += 1
    # faixa dourada sob o título
    for coluna in range(1, 2):
        ws.cell(row=2, column=coluna).border = Border(
            bottom=Side(style="medium", color=GOLD))


def aba_estrutura(wb, estrutura):
    ws = wb.create_sheet("Estrutura")
    colunas = ["unidade_id", "unidade", "nivel", "unidade_pai_id", "diretoria",
               "area", "campus", "papel_gestor", "titular_codigo", "headcount",
               "modo_predominante"]
    cabecalho(ws, colunas, [16, 42, 14, 16, 30, 22, 16, 38, 14, 12, 16])
    for i, (_, linha) in enumerate(estrutura.iterrows(), start=2):
        escrever_linha(ws, i, [linha[c] for c in colunas],
                       [CINZA_REF] * len(colunas))
        ws.row_dimensions[i].height = 27
    proteger(ws)


def aba_quantitativas(wb, estrutura, metas, resultados, exemplo):
    ws = wb.create_sheet("Metas_quantitativas")
    colunas = ["unidade_id", "unidade", "nivel", "area", "campus", "meta_id",
               "meta_nome", "unidade_medida", "direcao", "peso_pct", "meta",
               "resultado_sistema", "resultado_manual", "justificativa_ajuste",
               "resultado_final", "status_revisao"]
    cabecalho(ws, colunas,
              [16, 38, 13, 20, 15, 10, 30, 13, 13, 10, 14, 16, 16, 34, 15, 15])
    info = estrutura.set_index("unidade_id")
    res = resultados.set_index(["unidade_id", "meta_id"])["resultado"].to_dict()
    quant = metas[metas["tipo"] == "quantitativa"].reset_index(drop=True)
    for i, (_, linha) in enumerate(quant.iterrows(), start=2):
        unidade = info.loc[linha["unidade_id"]]
        manual = justificativa = None
        status = "Pendente"
        if exemplo and i == 2:
            # um ajuste manual demonstrativo, com justificativa
            manual = round(float(res[(linha["unidade_id"], linha["meta_id"])]) * 1.01, 2)
            justificativa = "Ajuste sintético de exemplo, com justificativa registrada."
            status = "Ajustado"
        elif exemplo:
            status = "Validado"
        valores = [linha["unidade_id"], unidade["unidade"], unidade["nivel"],
                   unidade["area"], unidade["campus"], linha["meta_id"],
                   linha["meta_nome"], linha["unidade_medida"], linha["direcao"],
                   linha["peso_pct"], linha["meta"],
                   res.get((linha["unidade_id"], linha["meta_id"])),
                   manual, justificativa,
                   f'=IF(M{i}<>"",M{i},L{i})', status]
        cores = [CINZA_REF] * 11 + [AZUL_SISTEMA, AMARELO_MANUAL,
                                    AMARELO_MANUAL, None, AMARELO_MANUAL]
        escrever_linha(ws, i, valores, cores, desbloqueadas=(13, 14, 16))
        for coluna in (10, 11, 12, 13, 15):
            ws.cell(row=i, column=coluna).number_format = '#,##0.00'
    ultima = len(quant) + 1
    validacao_status = DataValidation(
        type="list", formula1='"Pendente,Validado,Ajustado"',
        allow_blank=True, showErrorMessage=True,
        errorTitle="Status inválido",
        error="Escolher Pendente, Validado ou Ajustado.")
    ws.add_data_validation(validacao_status)
    validacao_status.add(f"P2:P{ultima}")
    validacao_num = DataValidation(
        type="decimal", operator="greaterThanOrEqual", formula1="0",
        allow_blank=True, showErrorMessage=True,
        errorTitle="Resultado inválido",
        error="Resultado manual deve ser número maior ou igual a zero.")
    ws.add_data_validation(validacao_num)
    validacao_num.add(f"M2:M{ultima}")
    # ajuste sem justificativa em destaque
    ws.conditional_formatting.add(
        f"N2:N{ultima}",
        FormulaRule(formula=[f'AND(M2<>"",N2="")'],
                    fill=PatternFill("solid", fgColor=VERMELHO_ALERTA)))
    proteger(ws)


def aba_qualitativos(wb, estrutura, metas, avaliacoes, exemplo):
    ws = wb.create_sheet("Itens_qualitativos")
    colunas = ["unidade_id", "unidade", "nivel", "area", "campus", "meta_id",
               "item_qualitativo", "peso_pct", "nota_1_a_5", "evidencia",
               "avaliador_papel", "data_avaliacao"]
    cabecalho(ws, colunas, [16, 38, 13, 20, 15, 10, 42, 10, 12, 52, 22, 16])
    info = estrutura.set_index("unidade_id")
    aval = avaliacoes.set_index(["unidade_id", "meta_id"]).to_dict("index")
    quali = metas[metas["tipo"] == "qualitativa"].reset_index(drop=True)
    for i, (_, linha) in enumerate(quali.iterrows(), start=2):
        unidade = info.loc[linha["unidade_id"]]
        nota = evidencia = avaliador = data = None
        if exemplo:
            registro = aval[(linha["unidade_id"], linha["meta_id"])]
            nota = int(registro["nota"])
            evidencia = registro["evidencia"]
            avaliador = registro["avaliador_papel"]
            data = registro["data_avaliacao"]
        valores = [linha["unidade_id"], unidade["unidade"], unidade["nivel"],
                   unidade["area"], unidade["campus"], linha["meta_id"],
                   linha["meta_nome"], linha["peso_pct"], nota, evidencia,
                   avaliador, data]
        cores = [CINZA_REF] * 8 + [LARANJA_QUALI] * 4
        escrever_linha(ws, i, valores, cores, desbloqueadas=(9, 10, 11, 12))
        ws.cell(row=i, column=8).number_format = '#,##0.00'
    ultima = len(quali) + 1
    validacao_nota = DataValidation(
        type="whole", operator="between", formula1="1", formula2="5",
        allow_blank=True, showErrorMessage=True,
        errorTitle="Nota inválida",
        error="Nota qualitativa deve ser inteiro entre 1 e 5.")
    ws.add_data_validation(validacao_nota)
    validacao_nota.add(f"I2:I{ultima}")
    ws.conditional_formatting.add(
        f"I2:I{ultima}",
        CellIsRule(operator="greaterThanOrEqual", formula=["4"],
                   fill=PatternFill("solid", fgColor=VERDE_OK)))
    ws.conditional_formatting.add(
        f"I2:I{ultima}",
        CellIsRule(operator="lessThanOrEqual", formula=["2"],
                   fill=PatternFill("solid", fgColor=VERMELHO_ALERTA)))
    ws.conditional_formatting.add(
        f"J2:J{ultima}",
        FormulaRule(formula=['AND(I2<>"",J2="")'],
                    fill=PatternFill("solid", fgColor=VERMELHO_ALERTA)))
    proteger(ws)


def aba_dicionario(wb):
    ws = wb.create_sheet("Dicionário")
    colunas = ["campo", "definição", "origem", "regra"]
    cabecalho(ws, colunas, [28, 72, 30, 58])
    linhas = [
        ("unidade_id", "Identificador da unidade na hierarquia", "Estrutura", "Existente e único por meta"),
        ("meta_id", "Identificador da meta ou item qualitativo", "Catálogo de metas", "Existente e único por unidade"),
        ("direcao", "Sentido de leitura do alcance", "Catálogo de metas", "maior_melhor ou menor_melhor"),
        ("peso_pct", "Peso da meta no score da unidade", "Cascata de metas", "Soma de 100% por unidade"),
        ("meta", "Valor pactuado para o ciclo", "Cascata de metas", "Somente leitura no template"),
        ("resultado_sistema", "Resultado importado do sistema fonte", "Importação automatizada", "Somente leitura"),
        ("resultado_manual", "Ajuste manual de exceção ao resultado", "Preenchimento manual", "Exige justificativa"),
        ("resultado_final", "Resultado que entra no fechamento", "Fórmula", "Ajuste manual, se houver; senão, sistema"),
        ("nota_1_a_5", "Avaliação do item qualitativo", "Preenchimento manual", "Inteiro de 1 a 5, com evidência"),
        ("evidencia", "Registro que sustenta a nota qualitativa", "Preenchimento manual", "Obrigatória com nota"),
        ("status_revisao", "Estado de conferência da linha", "Preenchimento manual", "Pendente, Validado ou Ajustado"),
    ]
    for i, valores in enumerate(linhas, start=2):
        escrever_linha(ws, i, list(valores), [CINZA_REF] * 4)
        ws.row_dimensions[i].height = 30
    proteger(ws)


def main():
    exemplo = "--exemplo" in sys.argv
    estrutura = pd.read_csv(RAIZ / "dados" / "estrutura.csv")
    metas = pd.read_csv(RAIZ / "dados" / "metas.csv")
    resultados = pd.read_csv(RAIZ / "dados" / "resultados_automatizados.csv")
    avaliacoes = pd.read_csv(
        RAIZ / "dados" / "avaliacoes_qualitativas_sinteticas.csv")
    wb = Workbook()
    aba_instrucoes(wb)
    aba_estrutura(wb, estrutura)
    aba_quantitativas(wb, estrutura, metas, resultados, exemplo)
    aba_qualitativos(wb, estrutura, metas, avaliacoes, exemplo)
    aba_dicionario(wb)
    (RAIZ / "template").mkdir(exist_ok=True)
    nome = "template_metas_exemplo.xlsx" if exemplo else "template_metas.xlsx"
    destino = RAIZ / "template" / nome
    wb.save(destino)
    print(f"template gerado: template/{nome} "
          f"({len(metas[metas['tipo'] == 'quantitativa'])} metas quantitativas, "
          f"{len(metas[metas['tipo'] == 'qualitativa'])} itens qualitativos)")


if __name__ == "__main__":
    main()
