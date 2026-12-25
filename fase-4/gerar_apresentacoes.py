#!/usr/bin/env python3
"""Etapa 5 — apresentações executiva e técnica da Fase 4 + visual-assinatura.
Números lidos de resultados/resultados.json (sem número manual
nos gráficos). Textos conferidos contra leitura-executiva.md e model-card.md.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt, Emu

BASE = Path(__file__).resolve().parent
E4 = BASE  # resultados/ e visuais/ na propria pasta fase-4
R = json.loads((E4 / "resultados" / "resultados.json").read_text(encoding="utf-8"))
VIS = BASE / "visuais"; VIS.mkdir(exist_ok=True)

BG = RGBColor(0x0B, 0x12, 0x20); CARD = RGBColor(0x16, 0x23, 0x3C)
GOLD = RGBColor(0xE8, 0xA3, 0x3D); TEAL = RGBColor(0x2F, 0xB3, 0xA6)
TXT = RGBColor(0xF2, 0xF5, 0xFA); MUT = RGBColor(0x9F, 0xB0, 0xC7)
LINE = RGBColor(0x2A, 0x3B, 0x5C)
SERIF, SANS = "Georgia", "Calibri"

# ---------- visual-assinatura ----------
def assinatura():
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": "#F2F5FA",
                         "axes.edgecolor": "#2A3B5C", "axes.labelcolor": "#9FB0C7",
                         "xtick.color": "#9FB0C7", "ytick.color": "#9FB0C7"})
    fig = plt.figure(figsize=(11, 5.6), facecolor="#0B1220")
    gs = fig.add_gridspec(2, 2, height_ratios=[3.2, 1], hspace=0.55, wspace=0.52,
                          left=0.07, right=0.97, top=0.86, bottom=0.10)
    fig.suptitle("Fase 4 em um quadro: teto do sinal, decisão na mesma capacidade, desenho temporal",
                 fontsize=13, fontweight="bold", color="#F2F5FA", x=0.07, ha="left")
    m, o, b = R["desenho_final_logistica_limiar_global"], R["oraculo_teto_sinal"], R["boosting_contraste"]
    ax = fig.add_subplot(gs[0, 0]); ax.set_facecolor("#0B1220")
    vals = [m["auc"], o["auc"], b["auc"]]
    ax.bar(["Logística\n(modelo)", "Oráculo\n(risco verdadeiro)", "Boosting\n(contraste)"],
           vals, color=["#E8A33D", "#2FB3A6", "#7E93B5"], width=0.62)
    ax.axhline(0.5, color="#9FB0C7", ls="--", lw=1)
    ax.text(0.5, 0.508, "acaso", fontsize=8, ha="center", color="#9FB0C7", bbox=dict(facecolor="#0B1220", edgecolor="none", pad=1.5))
    for i, v in enumerate(vals):
        ax.text(i, v + 0.012, f"{v:.3f}".replace(".", ","), ha="center", fontsize=11, fontweight="bold")
    ax.set_ylim(0.45, 0.65); ax.set_title("AUC fora da amostra temporal — modelo no teto", fontsize=11, loc="left")
    ax.tick_params(labelsize=9)
    for s in ["top", "right"]: ax.spines[s].set_visible(False)

    alt = R["alternativas_mesma_capacidade"]
    ordem = [("Regra simples", "regra_simples", "#7E93B5"), ("Score, limiar global", "score_global", "#E8A33D"),
             ("Oráculo global", "oraculo_global", "#2FB3A6"),
             ("Score por recorte", "score_recorte", "#5B6B85"),
             ("Aleatória esperada", "aleatoria_esperada", "#3D4E6B")]
    ax2 = fig.add_subplot(gs[0, 1]); ax2.set_facecolor("#0B1220")
    y = range(len(ordem))[::-1]
    for yi, (lab, k, c) in zip(y, ordem):
        v = alt[k]["capturadas_por_100"]
        ax2.barh(yi, v, color=c, height=0.58)
        ax2.text(v + 0.15, yi, f"{v:.2f}".replace(".", ","), va="center", fontsize=10, fontweight="bold")
    ax2.set_yticks(list(y)); ax2.set_yticklabels([o_[0] for o_ in ordem], fontsize=9)
    ax2.set_xlim(0, 13.2); ax2.set_xlabel("casos de turnover capturados por 100 admissões (~72 check-ins/100)", fontsize=9)
    ax2.set_title("Decisão na mesma capacidade — empate declarado", fontsize=11, loc="left")
    for s in ["top", "right"]: ax2.spines[s].set_visible(False)

    ax3 = fig.add_subplot(gs[1, :]); ax3.set_facecolor("#0B1220"); ax3.axis("off")
    ax3.set_xlim(0, 10); ax3.set_ylim(0, 1)
    ax3.plot([0.4, 9.6], [0.45, 0.45], color="#2A3B5C", lw=3, solid_capstyle="round")
    pontos = [(0.7, "TREINO\n2023 · n=2.624", "#2FB3A6", 0.78),
              (3.1, "MODELO CONGELADO\n2024-04-01", "#E8A33D", 0.78),
              (5.2, "LIMIAR (só scores)\nabr–dez/2024 · n=2.012", "#2FB3A6", 0.78),
              (7.3, "LIMIAR GLOBAL\n2024-12-31", "#E8A33D", 0.78),
              (9.2, "OPERAÇÃO / TESTE\njan–02/out/2025 · n=2.056", "#2FB3A6", 0.78)]
    for x, lab, c, ty in pontos:
        ax3.scatter([x], [0.45], s=170, color=c, zorder=3, edgecolors="#0B1220")
        ax3.text(x, ty, lab, ha="center", va="center", fontsize=8.5, fontweight="bold", linespacing=1.35)
    ax3.text(5, 0.08, "três safras disjuntas · embargo de 90 dias por construção · o teste nunca escolhe o próprio limiar",
             ha="center", fontsize=9, color="#9FB0C7")
    for ext, kw in [("png", {"dpi": 320}), ("svg", {})]:
        fig.savefig(VIS / f"visual-assinatura-fase-4.{ext}", facecolor="#0B1220", **kw)
    plt.close(fig)

# ---------- helpers pptx ----------
def novo():
    prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
    prs.core_properties.title = "Fase 4 — score de turnover em 90 dias"
    prs.core_properties.author = "people-analytics-lab"
    return prs

def slide(prs, kicker, titulo, nota=""):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = BG
    tb(s, 0.6, 0.32, 12.1, 0.35, kicker.upper(), 11, GOLD, bold=True, font=SANS)
    tb(s, 0.6, 0.62, 12.1, 1.05, titulo, 31 if len(titulo)<=52 else 26, TXT, bold=True, font=SERIF)
    ln = s.shapes.add_shape(1, Inches(0.6), Inches(1.62), Inches(12.13), Pt(1.2))
    ln.fill.solid(); ln.fill.fore_color.rgb = LINE; ln.line.fill.background()
    tb(s, 0.6, 7.08, 9.5, 0.3, "people-analytics-lab · Fase 4 · dados sintéticos · score alto nunca é veto", 10, MUT)
    tb(s, 11.9, 7.08, 0.85, 0.3, str(len(prs.slides.__iter__.__self__._sldIdLst)), 10, MUT, align=PP_ALIGN.RIGHT)
    if nota: s.notes_slide.notes_text_frame.text = nota
    return s

def tb(s, x, y, w, h, texto, size=16, cor=TXT, bold=False, font=SANS, align=PP_ALIGN.LEFT, spacing=1.12):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    for i, linha in enumerate(texto.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = linha; p.font.size = Pt(size); p.font.bold = bold
        p.font.name = font; p.font.color.rgb = cor; p.alignment = align
        p.line_spacing = spacing; p.space_after = Pt(4)
    return box

def bullets(s, x, y, w, h, itens, size=17, gap=10):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    for i, (forte, resto) in enumerate(itens):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = 1.15; p.space_after = Pt(gap)
        r = p.add_run(); r.text = "▸ " + forte; r.font.size = Pt(size); r.font.bold = True
        r.font.name = SANS; r.font.color.rgb = GOLD
        if resto:
            r2 = p.add_run(); r2.text = resto; r2.font.size = Pt(size)
            r2.font.name = SANS; r2.font.color.rgb = TXT
    return box

def card(s, x, y, w, h, valor, rotulo):
    sh = s.shapes.add_shape(5, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = CARD; sh.line.color.rgb = LINE; sh.line.width = Pt(1)
    sh.shadow.inherit = False
    tf = sh.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.14); tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]; p.text = valor; p.font.size = Pt(27); p.font.bold = True
    p.font.name = SANS; p.font.color.rgb = GOLD
    p2 = tf.add_paragraph(); p2.text = rotulo; p2.font.size = Pt(12.5)
    p2.font.name = SANS; p2.font.color.rgb = MUT; p2.line_spacing = 1.1
    return sh

def imagem(s, caminho, x, y, w):
    from PIL import Image
    iw, ih = Image.open(caminho).size
    s.shapes.add_picture(str(caminho), Inches(x), Inches(y), width=Inches(w), height=Inches(w * ih / iw))
    return w * ih / iw

def capa(prs, subtitulo, nota):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = BG
    tb(s, 0.7, 0.55, 11.9, 0.4, "PEOPLE-ANALYTICS-LAB · FASE 4", 12, GOLD, bold=True)
    tb(s, 0.7, 1.15, 11.9, 1.9, "Score de turnover em 90 dias:\nfila de acompanhamento, nunca veto", 40, TXT, bold=True, font=SERIF, spacing=1.08)
    tb(s, 0.7, 3.25, 11.6, 1.1, subtitulo, 18, RGBColor(0xD8, 0xE2, 0xF0), spacing=1.25)
    dados = [("0,577", "AUC fora da amostra temporal\nIC95 0,549–0,605"), ("26,2%", "dos casos de turnover capturados\nno top 20% · lift 1,31"),
             ("11,24", "casos de turnover capturados por 100\nmesma capacidade"), ("70,9", "check-ins exibidos\npor 100 admissões"),
             ("20%", "controle estratificado\nefeito desenhado, não medido")]
    for i, (v, r) in enumerate(dados):
        card(s, 0.7 + i * 2.48, 4.75, 2.28, 1.45, v, r)
    tb(s, 0.7, 6.55, 11.9, 0.4, "Machine learning aplicado supervisionado · modelo simples por escolha · rigor no desenho · dados sintéticos", 12.5, MUT)
    s.notes_slide.notes_text_frame.text = nota
    return s


def quadro(prs):
    s = slide(prs, "Visual-assinatura", "Fase 4 em um quadro",
              "Teto do sinal, decisão na mesma capacidade e desenho temporal em um único quadro.")
    imagem(s, VIS / "visual-assinatura-fase-4.png", 2.07, 1.8, 9.2)
    tb(s, 0.7, 6.62, 11.93, 0.4, "Modelo no teto do sinal, empate com a regra simples declarado, limiar herdado da safra anterior.", 14, MUT)

# ---------- executiva (8) ----------
def executiva():
    prs = novo()
    capa(prs, "Classificação supervisionada de turnover em 90 dias (desligamento até 90 dias após a admissão), com validação temporal, calibração e regra de uso governada. "
              "O modelo é deliberadamente simples e explicável; o rigor está no desenho.",
         "Abrir pela decisão, não pelo AUC: fila de acompanhamento sob capacidade limitada. Score alto nunca é veto.")
    s = slide(prs, "A decisão", "Priorizar acompanhamento sob capacidade limitada",
              "Só o que se sabe na admissão. Carga já desconta o controle de 20%.")
    bullets(s, 0.7, 2.0, 7.3, 4.4, [
        ("Na admissão, ", "campus, operação, modo de trabalho, escolaridade e faixa salarial ordenam a fila."),
        ("Faixa alta: ", "check-ins nos dias 7, 30 e 60."),
        ("Faixa média: ", "check-in no dia 30. Baixa: nenhum check-in da fila."),
        ("Uso proibido: ", "veto de contratação ou permanência, estigma, decisão sem registro humano.")], 18, 14)
    card(s, 8.5, 2.0, 4.1, 1.55, "70,9 / 100", "check-ins exibidos por 100 admissões")
    card(s, 8.5, 3.85, 4.1, 1.55, "32,3%", "turnover em 90 dias na faixa alta do teste")
    s = slide(prs, "Desenho", "Três safras, embargo verificável por datas",
              "Treino 2023, limiar só com scores de 2024, operação/teste 2025. O teste nunca escolhe o próprio limiar.")
    imagem(s, E4 / "visuais" / "linha-do-tempo.png", 0.7, 1.95, 11.93)
    tb(s, 0.7, 5.85, 11.93, 0.9, "Limiar global p50=0,234 e p80=0,299, congelado em 2024-12-31 e aplicado na admissão. "
       "Embargo de 90 dias por construção — é o que separa uso real de retrospectiva.", 16, MUT)
    s = slide(prs, "Resultado", "Discriminação modesta, declarada — modelo no teto do sinal",
              "Oráculo com risco verdadeiro faz o mesmo AUC: não falta algoritmo, falta sinal. Boosting pior e mal calibrado.")
    imagem(s, E4 / "visuais" / "teto-do-sinal.png", 0.7, 1.9, 8.1)
    bullets(s, 9.15, 2.1, 3.55, 4.2, [
        ("AUC 0,577 ", "(IC95 0,549–0,605)"), ("Captura 26,2% ", "no top 20%"),
        ("ECE 0,015 ", "calibração"), ("Boosting 0,554 ", "e ECE 0,066: complexidade não entrou")], 16, 12)
    s = slide(prs, "Decisão na mesma capacidade", "Score e regra simples empatam — e isso é dito",
              "Diferença de 0,10 por 100, cerca de duas pessoas. Valor do score: ordenação fina, calibração, limiar rastreável, auditoria.")
    imagem(s, E4 / "visuais" / "preco-das-escolhas.png", 0.7, 1.9, 8.1)
    bullets(s, 9.15, 2.1, 3.55, 4.4, [
        ("11,24 ", "score, limiar global"), ("11,33 ", "regra simples declarada"),
        ("9,65 ", "aleatória esperada"), ("−0,97/100 ", "preço de equalizar cobertura por recorte")], 16, 12)
    s = slide(prs, "Sucesso e retorno", "Sucesso não é AUC: é decisão, custo e efeito mensurável",
              "Retorno só em cenários. Poder insuficiente declarado na mesma página do resultado.")
    bullets(s, 0.7, 2.0, 7.4, 4.6, [
        ("Break-even central: ", "1,20 casos de turnover evitados por 100 (custo R$ 2.659/100; redução relativa de 23,9% na faixa alta exibida)."),
        ("Grade de cenários: ", "0,40 a 3,19 casos de turnover evitados por 100. Nenhum retorno realizado é alegado."),
        ("Poder do controle: ", "efeito mínimo detectável de 16,4 p.p. (50,7% relativo) — acima do exigido. Ampliar safra ou tempo de leitura antes de prometer retorno.")], 17, 14)
    card(s, 8.55, 2.0, 4.05, 1.55, "1,20 / 100", "casos de turnover evitados no break-even central")
    card(s, 8.55, 3.85, 4.05, 1.55, "16,4 p.p.", "efeito mínimo detectável do controle")
    s = slide(prs, "Limites e critério de parar", "Score não vira ritual",
              "Fechar com limites antes da pergunta: dados sintéticos, efeito desenhado não medido, sem produção alegada.")
    bullets(s, 0.7, 2.0, 11.9, 4.6, [
        ("Parar ou revisar se ", "a fila não ganhar das alternativas na mesma capacidade, a calibração degradar, a carga passar da capacidade ou o efeito ficar abaixo do break-even."),
        ("Cobertura monitorada, não equalizada: ", "sinalização alta em Natal 43,8% e presencial 34,5%, concentração declarada com precisão ao lado."),
        ("Limites: ", "dados sintéticos de empresa fictícia; efeito do acompanhamento desenhado, não medido; auditoria operacional sem atributos protegidos; sem produção nem MLOps alegados."),
        ("Reprodução: ", "pipeline único testado (8 testes), versões fixadas, números de manchete travados.")], 17, 13)
    quadro(prs); prs.save(BASE / "fase-4-executiva.pptx")

# ---------- técnica (13) ----------
def tecnica():
    prs = novo()
    capa(prs, "Versão técnica: estimando, vazamento, modelo, calibração, regra de uso, experimento, retorno em cenários e reprodução.",
         "Mesma tese da executiva, com o desenho aberto para defesa técnica.")
    s = slide(prs, "Pergunta e estimando", "Priorizar acompanhamento em 90 dias, na admissão",
              "Unidade é a admissão; decisão só com o que se sabe nela; desfecho turnover até 90 dias após a admissão com janela completa.")
    bullets(s, 0.7, 2.0, 7.4, 4.6, [
        ("População: ", "8.000 admissões sintéticas; 7.357 com janela completa de 90 dias; turnover de 24,7%. Censurados fora, nunca retidos."),
        ("Features: ", "campus, operação, modo de trabalho, escolaridade e faixa salarial — salário em faixas, não linear."),
        ("Resultado do modelo: ", "probabilidade na admissão convertida em faixa alta/média/baixa para ordenar a fila.")], 17, 13)
    card(s, 8.55, 2.0, 4.05, 1.55, "7.357", "admissões com janela completa de 90 dias")
    card(s, 8.55, 3.85, 4.05, 1.55, "24,7%", "turnover até 90 dias na base completa")
    s = slide(prs, "Validação temporal", "Três safras disjuntas, embargo por construção",
              "Modelo congelado 2024-04-01; limiar sem rótulos da safra de limiar; teste 2025.")
    imagem(s, E4 / "visuais" / "linha-do-tempo.png", 0.7, 1.95, 11.93)
    tb(s, 0.7, 5.85, 11.93, 0.9, "Pré-processamento dentro do Pipeline, ajustado só no treino: nenhuma estatística do teste entra na transformação. "
       "Embargo verificável por datas e por teste automatizado.", 16, MUT)
    s = slide(prs, "Modelo", "Logística explicável; complexidade precisa merecer entrar",
              "Stack Python, pandas, numpy, scikit-learn. OR de operação é ruído declarado: efeito plantado zero.")
    bullets(s, 0.7, 2.0, 7.3, 4.6, [
        ("Stack: ", "Python · pandas · numpy · scikit-learn (Pipeline, ColumnTransformer, OneHotEncoder, LogisticRegression)."),
        ("Hiperparâmetros: ", "alpha=1,0, solver=lbfgs, max_iter=1000; poucos e declarados."),
        ("Contraste: ", "HistGradientBoostingClassifier padrão, semente 42 — AUC 0,554 e ECE 0,066. Não entrou."),
        ("Referências: ", "Belo Horizonte, Atendimento, Híbrido, Ensino médio, acima de R$ 2.500.")], 16.5, 12)
    card(s, 8.5, 2.0, 4.1, 1.4, "OR 1,52", "faixa até R$ 1.900")
    card(s, 8.5, 3.6, 4.1, 1.4, "OR 1,45 · 1,31", "Natal · presencial")
    tb(s, 8.5, 5.2, 4.1, 0.8, "Operação: OR 1,07–1,18, ruído de estimação declarado.", 13.5, MUT)
    s = slide(prs, "Métricas e calibração", "No teto do sinal plantado",
              "Oráculo usa efeitos documentados do gerador só para medir teto; não é feature.")
    imagem(s, E4 / "visuais" / "teto-do-sinal.png", 0.7, 1.9, 8.1)
    bullets(s, 9.15, 2.1, 3.55, 4.4, [
        ("Logística: ", "0,577 · 26,2% · ECE 0,015"), ("Oráculo: ", "0,577 · 26,2% · ECE 0,011"),
        ("Boosting: ", "0,554 · 23,6% · ECE 0,066"), ("Leitura: ", "falta sinal, não algoritmo")], 15.5, 11)
    s = slide(prs, "Regra de uso", "Limiar global da safra anterior, controle estratificado",
              "Alta 19,4%, média 30,4%, baixa 50,1% no teste. Controle sem score exibido, gestão usual mantida.")
    bullets(s, 0.7, 2.0, 7.4, 4.6, [
        ("Limiar: ", "p50=0,234 e p80=0,299 da safra de limiar, congelado em 2024-12-31."),
        ("Faixas no teste: ", "alta 19,4% (turnover 32,3%), média 30,4%, baixa 50,1%; carga exibida 70,9/100."),
        ("Controle: ", "20% estratificado por faixa × campus × modo, maior resto, semente 42; 30 estratos, desvio menor que uma pessoa."),
        ("Efeito: ", "desenhado, não medido — sempre nessa frase.")], 16.5, 12)
    card(s, 8.55, 2.0, 4.05, 1.55, "p80 = 0,299", "limiar da faixa alta, safra anterior")
    card(s, 8.55, 3.85, 4.05, 1.55, "20,0%", "controle estratificado no teste")
    s = slide(prs, "Mesma capacidade", "Alternativas comparadas com a mesma régua",
              "Empate score/regra declarado; equalização custa 0,97/100.")
    imagem(s, E4 / "visuais" / "preco-das-escolhas.png", 0.7, 1.9, 8.1)
    bullets(s, 9.15, 2.1, 3.55, 4.4, [
        ("Por check-in: ", "score 0,158 · regra 0,157"), ("Aleatória: ", "0,134 por check-in"),
        ("Recorte: ", "0,143 por check-in"), ("Valor do score: ", "ordenação, calibração, auditoria")], 15.5, 11)
    s = slide(prs, "Cobertura", "Monitoramento com concentração declarada",
              "Sem atributos protegidos; sem promessa de equidade demográfica. Precisão da alta ao lado da sinalização.")
    imagem(s, E4 / "visuais" / "cobertura-monitoramento.png", 0.7, 1.9, 8.1)
    bullets(s, 9.15, 2.1, 3.55, 4.4, [
        ("Natal 43,8% ", "de sinalização alta; precisão 30,8%"),
        ("Presencial 34,5%; ", "precisão 34,4%"), ("Remoto 3,5%; ", "precisão 6,7% (n=15)"),
        ("Tabelas: ", "5 dimensões, supressão n<30 marcada")], 15.5, 11)
    s = slide(prs, "Retorno em cenários", "Break-even declarado, nenhum ROI inventado",
              "Valor líquido = casos de turnover evitados × reposição − check-ins × custo. Grade completa no pacote.")
    bullets(s, 0.7, 2.0, 7.4, 4.6, [
        ("Cenários: ", "reposição 0,5×/1×/2× salário; check-in de 30 min a R$ 50/75/100 por hora."),
        ("Central: ", "custo R$ 2.659/100; break-even 1,20 casos de turnover evitados/100; redução relativa exigida de 23,9% na alta exibida."),
        ("Grade: ", "0,40 a 3,19 casos de turnover evitados por 100 conforme premissas — premissa explícita, não realizado.")], 17, 13)
    card(s, 8.55, 2.0, 4.05, 1.55, "R$ 2.659 / 100", "custo da operação no cenário central")
    card(s, 8.55, 3.85, 4.05, 1.55, "23,9%", "redução relativa exigida na faixa alta exibida")
    s = slide(prs, "Experimento e poder", "O desenho atual não detecta o efeito que pagaria a operação",
              "Primária turnover até 90 dias na faixa alta, intenção de tratar; secundária 180 dias contra adiamento.")
    bullets(s, 0.7, 2.0, 7.4, 4.6, [
        ("Faixa alta: ", "exibida n=319, controle n=80, turnover de 32,3%."),
        ("MDE: ", "16,4 p.p. (50,7% relativo), alfa 5% e poder 80% — acima dos 23,9% exigidos."),
        ("Consequência: ", "ampliar safra ou tempo de leitura antes de prometer retorno; guardrails de carga, cobertura e uso como veto.")], 17, 13)
    card(s, 8.55, 2.0, 4.05, 1.55, "n=319 × 80", "faixa alta exibida × controle")
    card(s, 8.55, 3.85, 4.05, 1.55, "16,4 p.p.", "efeito mínimo detectável")
    s = slide(prs, "Reprodução e governança", "Pipeline único, testes travando manchetes",
              "Versões fixadas incluindo scikit-learn; fila auditável com responsável, prazo e registro humano.")
    bullets(s, 0.7, 2.0, 11.9, 4.6, [
        ("Reprodução: ", "pip install -r requirements.txt → pipeline_fase4.py → 8 testes → gerar_visuais.py. Números gerados de resultados/, sem número manual nos visuais."),
        ("Testes travam: ", "população, safras e embargo por datas, faixa salarial, limiar global, teto do oráculo, preço da equalização, equilíbrio do controle e manchetes."),
        ("Governança: ", "lista sem probabilidade/faixa do controle, ordenada por data e faixa, responsável e prazo, decisão humana registrada; deriva e retreino desenhados, não operados.")], 16.5, 12)
    s = slide(prs, "Limites e defesa", "O que dizer antes da pergunta",
              "Postura calibrada: domínio adequado e em consolidação sobre base estatística sênior, sem blefe.")
    bullets(s, 0.7, 2.0, 11.9, 4.6, [
        ("“AUC só 0,577?” ", "— discriminação modesta e no teto do sinal: oráculo com risco verdadeiro faz 0,577. Falta sinal, não algoritmo."),
        ("“Efeito do controle?” ", "— desenhado, não medido; poder insuficiente declarado (MDE 16,4 p.p.)."),
        ("“Retorno?” ", "— break-even em cenários (1,20/100 no central); nenhum realizado alegado."),
        ("“Domina ML?” ", "— ML aplicado em consolidação sobre base estatística sênior; modelo simples por escolha, rigor no desenho, sem produção alegada.")], 16.5, 12)
    quadro(prs); prs.save(BASE / "fase-4-tecnica.pptx")

if __name__ == "__main__":
    assinatura(); executiva(); tecnica()
    print("ok", sorted(p.name for p in BASE.glob("*.pptx")), sorted(p.name for p in VIS.iterdir()))
