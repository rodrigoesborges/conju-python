# -*- coding: utf-8 -*-
"""Gera os decks de slides das Aulas 1 e 2 (formato PPTX, 16:9).

Aula 1 - tabelas do projeto: seleção, filtragem e gráfico de linha.
Aula 2 - Streamlit por dentro, servir local/público (nginx) e aba Relatório.
"""
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

RAIZ = Path(__file__).resolve().parent.parent
CAPTURAS = RAIZ / "demo" / "capturas"

AZUL = RGBColor(0x1F, 0x4E, 0x79)
AZUL_MEDIO = RGBColor(0x2E, 0x75, 0xB6)
AZUL_PASTEL = RGBColor(0xEA, 0xF1, 0xF8)
CINZA = RGBColor(0x40, 0x40, 0x40)
CINZA_CLARO = RGBColor(0x80, 0x80, 0x80)
BRANCO = RGBColor(0xFF, 0xFF, 0xFF)
CREME = RGBColor(0xF7, 0xF4, 0xEC)
FUNDO_CODIGO = RGBColor(0x21, 0x25, 0x2B)
BORDA_CODIGO = RGBColor(0x39, 0x40, 0x4A)
TEXTO_CODIGO = RGBColor(0xE6, 0xE6, 0xE6)
COMENTARIO = RGBColor(0x8A, 0xB4, 0x8F)
PROMPT = RGBColor(0xC5, 0x8A, 0xE0)

FONTE = "Calibri"
MONO = "Consolas"

LARGO = Inches(13.333)
ALTO = Inches(7.5)
MARGEM = Inches(0.55)
CONTEUDO_W = Inches(12.23)


def nova_apresentacao():
    prs = Presentation()
    prs.slide_width = LARGO
    prs.slide_height = ALTO
    return prs


def slide_vazio(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _sem_sombra(forma):
    try:
        forma.shadow.inherit = False
    except Exception:
        pass


def caixa(slide, x, y, w, h):
    forma = slide.shapes.add_textbox(x, y, w, h)
    tf = forma.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    return tf


def paragrafo(tf, primeiro=False):
    return tf.paragraphs[0] if primeiro else tf.add_paragraph()


def run(par, texto, tamanho, cor, negrito=False, fonte=FONTE, italico=False):
    r = par.add_run()
    r.text = texto
    r.font.size = Pt(tamanho)
    r.font.bold = negrito
    r.font.italic = italico
    r.font.color.rgb = cor
    r.font.name = fonte
    return r


def cabecalho(slide, titulo, numero=None, rodape="conju-python - Painel de Conjuntura - UnDF"):
    tf = caixa(slide, MARGEM, Inches(0.3), CONTEUDO_W, Inches(0.7))
    par = paragrafo(tf, primeiro=True)
    run(par, titulo, 26, AZUL, negrito=True)
    linha = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, MARGEM, Inches(1.0), Inches(1.5), Inches(0.05))
    linha.fill.solid()
    linha.fill.fore_color.rgb = AZUL_MEDIO
    linha.line.fill.background()
    _sem_sombra(linha)
    tf = caixa(slide, MARGEM, Inches(7.12), Inches(10.5), Inches(0.3))
    par = paragrafo(tf, primeiro=True)
    run(par, rodape, 9, CINZA_CLARO)
    if numero is not None:
        tf = caixa(slide, Inches(12.35), Inches(7.12), Inches(0.45), Inches(0.3))
        par = paragrafo(tf, primeiro=True)
        par.alignment = PP_ALIGN.RIGHT
        run(par, str(numero), 10, CINZA_CLARO)


def capa(prs, aula, titulo, subtitulo):
    slide = slide_vazio(prs)
    fundo = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, LARGO, ALTO)
    fundo.fill.solid()
    fundo.fill.fore_color.rgb = AZUL
    fundo.line.fill.background()
    _sem_sombra(fundo)
    faixa = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(4.95), LARGO, Inches(0.06))
    faixa.fill.solid()
    faixa.fill.fore_color.rgb = AZUL_MEDIO
    faixa.line.fill.background()
    _sem_sombra(faixa)
    tf = caixa(slide, MARGEM, Inches(1.7), CONTEUDO_W, Inches(0.5))
    par = paragrafo(tf, primeiro=True)
    run(par, aula.upper(), 15, RGBColor(0x9E, 0xC5, 0xEA), negrito=True)
    tf = caixa(slide, MARGEM, Inches(2.35), CONTEUDO_W, Inches(1.6))
    par = paragrafo(tf, primeiro=True)
    run(par, titulo, 33, BRANCO, negrito=True)
    tf = caixa(slide, MARGEM, Inches(5.25), CONTEUDO_W, Inches(0.9))
    par = paragrafo(tf, primeiro=True)
    run(par, subtitulo, 18, RGBColor(0xD4, 0xE4, 0xF2))
    tf = caixa(slide, MARGEM, Inches(6.7), CONTEUDO_W, Inches(0.4))
    par = paragrafo(tf, primeiro=True)
    run(par, "github.com/rodrigoesborges/conju-python  ·  ABP Introdução à Programação 1", 12, RGBColor(0xA9, 0xC1, 0xD9))
    return slide


def lista(slide, itens, x=MARGEM, y=Inches(1.35), w=CONTEUDO_W, h=Inches(5.6), tamanho=16, cor=CINZA):
    tf = caixa(slide, x, y, w, h)
    primeiro = True
    for item in itens:
        nivel, texto = (0, item) if isinstance(item, str) else item
        nivel = int(nivel)
        par = paragrafo(tf, primeiro=primeiro)
        primeiro = False
        par.level = nivel
        par.space_after = Pt(7)
        par.line_spacing = 1.05
        rotulo, resto = texto, ""
        if nivel == 0 and ": " in texto[:60]:
            rotulo, resto = texto.split(": ", 1)
            if len(rotulo) > 34 or "\n" in rotulo:
                rotulo, resto = texto, ""
        prefixo = "• " if nivel == 0 else "– "
        recuo = "" if nivel == 0 else "    "
        run(par, recuo + prefixo, tamanho, AZUL_MEDIO if nivel == 0 else CINZA_CLARO)
        if resto:
            run(par, rotulo + ": ", tamanho, cor, negrito=True)
            run(par, resto, tamanho, cor)
        else:
            run(par, rotulo, tamanho, cor)
    return tf


def codigo(slide, texto, x=MARGEM, y=Inches(1.35), w=CONTEUDO_W, h=Inches(2.6), tamanho=13, shell=False):
    forma = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    try:
        forma.adjustments[0] = 0.035
    except Exception:
        pass
    forma.fill.solid()
    forma.fill.fore_color.rgb = FUNDO_CODIGO
    forma.line.color.rgb = BORDA_CODIGO
    forma.line.width = Pt(1)
    _sem_sombra(forma)
    tf = forma.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.22)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.14)
    tf.margin_bottom = Inches(0.1)
    primeiro = True
    for linha_texto in texto.split("\n"):
        par = paragrafo(tf, primeiro=primeiro)
        primeiro = False
        par.line_spacing = 1.04
        tira = linha_texto.strip()
        if not tira:
            run(par, " ", tamanho, TEXTO_CODIGO, fonte=MONO)
            continue
        if tira.startswith("#"):
            run(par, linha_texto, tamanho, COMENTARIO, fonte=MONO)
            continue
        if shell and tira.startswith("$"):
            run(par, "$ ", tamanho, PROMPT, negrito=True, fonte=MONO)
            run(par, linha_texto[2:], tamanho, TEXTO_CODIGO, fonte=MONO)
            continue
        if " #" in linha_texto:
            antes, comentario = linha_texto.split(" #", 1)
            run(par, antes, tamanho, TEXTO_CODIGO, fonte=MONO)
            run(par, " #" + comentario, tamanho, COMENTARIO, fonte=MONO)
            continue
        run(par, linha_texto, tamanho, TEXTO_CODIGO, fonte=MONO)
    return forma


def imagem(slide, caminho, x, y, w=None, h=None, borda=True):
    with Image.open(caminho) as img:
        razao = img.height / img.width
    if w is not None and h is None:
        h = Inches(w / 914400 * razao)
    elif h is not None and w is None:
        w = Inches(h / 914400 / razao)
    pic = slide.shapes.add_picture(str(caminho), x, y, width=w, height=h)
    if borda:
        pic.line.color.rgb = RGBColor(0xC9, 0xD3, 0xDC)
        pic.line.width = Pt(1)
    return pic


def legenda(slide, texto, x, y, w, tamanho=12):
    tf = caixa(slide, x, y, w, Inches(0.4))
    par = paragrafo(tf, primeiro=True)
    par.alignment = PP_ALIGN.CENTER
    run(par, texto, tamanho, CINZA_CLARO, italico=True)


def caixa_fluxo(slide, texto, x, y, w, h, fundo=AZUL_PASTEL, cor=AZUL, tamanho=11.5):
    forma = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    try:
        forma.adjustments[0] = 0.12
    except Exception:
        pass
    forma.fill.solid()
    forma.fill.fore_color.rgb = fundo
    forma.line.color.rgb = AZUL_MEDIO
    forma.line.width = Pt(1.25)
    _sem_sombra(forma)
    tf = forma.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    linhas = texto.split("\n")
    for i, linha_texto in enumerate(linhas):
        par = paragrafo(tf, primeiro=(i == 0))
        par.alignment = PP_ALIGN.CENTER
        par.line_spacing = 1.0
        run(par, linha_texto, tamanho, cor, negrito=(i == 0))
    return forma


def seta(slide, x, y, w=Inches(0.32), h=Inches(0.22)):
    forma = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x, y, w, h)
    forma.fill.solid()
    forma.fill.fore_color.rgb = AZUL_MEDIO
    forma.line.fill.background()
    _sem_sombra(forma)
    return forma


def tabela(slide, dados, x, y, w, larguras, cabecalho_h=Inches(0.55), tamanho=12):
    linhas, colunas = len(dados), len(dados[0])
    quadro = slide.shapes.add_table(linhas, colunas, x, y, w, cabecalho_h * linhas)
    tab = quadro.table
    for i, largura in enumerate(larguras):
        tab.columns[i].width = largura
    for r in range(linhas):
        tab.rows[r].height = cabecalho_h
        for c in range(colunas):
            celula = tab.cell(r, c)
            celula.vertical_anchor = MSO_ANCHOR.MIDDLE
            celula.margin_left = Inches(0.09)
            celula.margin_right = Inches(0.07)
            celula.margin_top = Inches(0.03)
            celula.margin_bottom = Inches(0.03)
            tf = celula.text_frame
            tf.word_wrap = True
            par = tf.paragraphs[0]
            par.line_spacing = 1.0
            valor = dados[r][c]
            if r == 0:
                celula.fill.solid()
                celula.fill.fore_color.rgb = AZUL
                run(par, valor, tamanho + 0.5, BRANCO, negrito=True)
            else:
                celula.fill.solid()
                celula.fill.fore_color.rgb = BRANCO if r % 2 else CREME
                if c == 0:
                    run(par, valor, tamanho, AZUL, negrito=True)
                elif valor in ("Nativa", "Nativo"):
                    run(par, valor, tamanho, RGBColor(0x2F, 0x7D, 0x32), negrito=True)
                else:
                    run(par, valor, tamanho, CINZA)
    return tab


ALT_16_10 = 10 / 16


# --------------------------------------------------------------------------- #
# AULA 1
# --------------------------------------------------------------------------- #
def aula1(prs):
    capa(
        prs,
        "Aula 1",
        "Tabelas e gráficos de conjuntura\ncom o stack do projeto",
        "Seleção e filtragem das tabelas dos grupos e o gráfico de linha\n"
        "com pandas + Plotly + Streamlit",
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Roteiro", 2)
    lista(
        slide,
        [
            "1.  O projeto conju-python e o fluxo de dados (do cache de CSVs à tela)",
            "2.  O stack escolhido: pandas + Plotly + Streamlit (+ streamlit-aggrid)",
            "3.  Por que Streamlit? comparação com Dash, Shiny e Panel",
            "4.  Seleção de tabelas: do conjunto gerado pelo grupo até uma tabela",
            "5.  Filtragem de períodos: a regra do \"apenas o observado\"",
            "6.  Gráfico de linha: do mínimo (7 linhas) ao padrão do projeto",
            "7.  Mão na massa: rodar o painel, os demos e o desafio do seu grupo",
        ],
        y=Inches(1.5), tamanho=17,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "O projeto: painel de conjuntura em Python", 3)
    lista(
        slide,
        [
            "Painel construído a partir das tabelas produzidas pelos grupos de alunos",
            "8 abas: 7 grupos (Atividade, Trabalho, Fiscal, Monetária, Externo, América Latina, Geopolítica) + Relatório",
            "Fontes oficiais: BCB/SGS, IBGE/SIDRA, Ipeadata, Banco Mundial, BIS, DBnomics",
            "37 CSVs no cache (TABELA BASE) alimentam 22 TABELAS FINAIS",
            "Roda com streamlit run app.py; lê o cache local e só volta às APIs no botão \"Atualizar dados\"",
        ],
        x=MARGEM, y=Inches(1.4), w=Inches(5.05), tamanho=14,
    )
    imagem(slide, CAPTURAS / "01_painel_atividade.png", Inches(5.85), Inches(1.45), w=Inches(6.9))
    legenda(slide, "streamlit run app.py - aba Atividade (dados reais)", Inches(5.85), Inches(5.95), Inches(6.9))

    slide = slide_vazio(prs)
    cabecalho(slide, "O fluxo de dados do projeto", 4)
    passos = [
        "APIs oficiais\nBCB · IBGE · BM · BIS",
        "conju/dados.py\nbaixar() + retries",
        "cache/*.csv\nTABELA BASE (longa)",
        "conju/grupos/g*.py\ntabelas(data_ref)",
        "app.py\nAgGrid + Plotly",
    ]
    x = Inches(0.55)
    for i, passo in enumerate(passos):
        caixa_fluxo(slide, passo, x, Inches(2.0), Inches(2.2), Inches(1.15))
        if i < 4:
            seta(slide, x + Inches(2.26), Inches(2.46))
        x += Inches(2.56)
    lista(
        slide,
        [
            "O painel não conversa com as APIs em tempo real: ele lê os CSVs do cache/ (uma subpasta por grupo)",
            "tabelas(data_ref) aplica a metodologia do README: acumulados (TI1/TI2) e TABELA FINAL (últimos períodos)",
            "Falha em uma fonte não derruba as demais: o resumo de status aparece na barra lateral",
        ],
        y=Inches(3.8), tamanho=15,
    )
    legenda(slide, "python -m conju baixar  preenche o cache; o botão \"Atualizar dados\" refaz o download", MARGEM, Inches(6.3), CONTEUDO_W)

    slide = slide_vazio(prs)
    cabecalho(slide, "A TABELA BASE: formato longo, 3 colunas", 5)
    lista(
        slide,
        [
            "Toda tabela do grupo vira um CSV com periodo | indicador | valor",
            "Uma linha por período × indicador: é o formato ideal para filtrar e desenhar",
            "Exemplo real: cache/g4_politica_monetaria/selic_meta.csv",
        ],
        y=Inches(1.35), tamanho=15,
    )
    tabela(
        slide,
        [
            ["periodo", "indicador", "valor"],
            ["2026-10-01", "Selic meta (% a.a.)", "13.75"],
            ["2026-11-01", "Selic meta (% a.a.)", "13.75"],
            ["2026-12-01", "Selic meta (% a.a.)", "13.75"],
        ],
        MARGEM, Inches(2.6), Inches(6.2),
        [Inches(1.9), Inches(2.7), Inches(1.6)], cabecalho_h=Inches(0.45), tamanho=13,
    )
    lista(
        slide,
        [
            ("1", "A TABELA FINAL (a que aparece no painel) é o oposto: larga, com linhas = indicadores e colunas = últimos períodos + acumulados"),
            ("1", "Base longa alimenta gráficos; tabela final serve para ler - o painel usa as duas (campos df e base da Tabela)"),
        ],
        y=Inches(4.85), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "O stack do projeto", 6)
    lista(
        slide,
        [
            "pandas: leitura, filtragem e transformação dos dados (TABELA BASE → acumulados → TABELA FINAL)",
            "Plotly: gráficos interativos (linha, pizza, barras) com zoom e hover",
            "Streamlit: transforma o script Python em site - sem HTML, sem CSS, sem callbacks",
            "streamlit-aggrid: tabelas em grade interativa (redimensionar colunas, rolar)",
            "Tudo em português brasileiro: títulos, eixos, meses abreviados e estilo sóbrio de boletim",
            "Instalação: pip install -r requirements.txt (pandas, streamlit, plotly, streamlit-aggrid, openai...)",
        ],
        y=Inches(1.45), tamanho=16,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Comparação rápida: 4 plataformas de dashboards em Python", 7)
    dados = [
        ["Critério", "Dash", "Shiny (Python)", "Streamlit", "Panel"],
        [
            "Facilidade p/ iniciantes",
            "Média - exige entender callbacks (reatividade por decorador)",
            "Boa - reatividade declarativa, mais direta",
            "Ótima - script linear, sem callbacks; o mais fácil de começar",
            "Média/Boa - ok com Plotly, mas a API tem várias formas de fazer a mesma coisa (confunde)",
        ],
        [
            "Proximidade com R",
            "Baixa",
            "Altíssima - mesmo paradigma do Shiny em R (portabilidade de conhecimento)",
            "Baixa",
            "Nenhuma",
        ],
        ["Pandas / Plotly", "Nativo", "Nativo", "Nativo", "Nativo"],
    ]
    tabela(
        slide, dados, MARGEM, Inches(1.5), CONTEUDO_W,
        [Inches(2.1), Inches(2.3), Inches(2.6), Inches(2.6), Inches(2.63)],
        cabecalho_h=Inches(0.5), tamanho=11.5,
    )
    legenda(slide, "Escolha do projeto: Streamlit - critério central foi facilidade para iniciantes", MARGEM, Inches(4.6), CONTEUDO_W)

    slide = slide_vazio(prs)
    cabecalho(slide, "Por que Streamlit?", 8)
    lista(
        slide,
        [
            "Para quem começa, ganha disparado: script comum (import pandas → st.plotly_chart) e já tem dashboard rodando com streamlit run app.py",
            "Zero callbacks, zero HTML - cada elemento é uma chamada de função na ordem em que aparece",
            "A desvantagem (reexecução total do script, performance em apps muito grandes) só aparece tardiamente",
            "O modelo mental migra fácil depois para Dash ou Shiny se o app crescer",
            "Shiny seria a escolha se o peso fosse proximidade com R; o critério central foi facilidade para iniciantes",
            "Também é o que tem mais tutoriais e comunidade em português",
            "Stack sugerida para começar: pandas + plotly + streamlit + streamlit-aggrid - em ~30 linhas já há um painel funcional com dados do SIDRA/Novo CAGED",
        ],
        y=Inches(1.4), tamanho=15,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "O painel mínimo: 10 linhas", 9)
    codigo(
        slide,
        "import pandas as pd\n"
        "import plotly.express as px\n"
        "import streamlit as st\n"
        "\n"
        "st.title(\"Selic - meta (% a.a.)\")\n"
        "\n"
        "base = pd.read_csv(\n"
        "    \"cache/g4_politica_monetaria/selic_meta.csv\",\n"
        "    parse_dates=[\"periodo\"])\n"
        "base = base[base[\"periodo\"] >= \"2020-01-01\"]\n"
        "\n"
        "st.plotly_chart(px.line(base, x=\"periodo\", y=\"valor\",\n"
        "                        title=\"Taxa Selic meta\"))",
        x=MARGEM, y=Inches(1.45), w=Inches(6.15), h=Inches(3.6), tamanho=12.5,
    )
    imagem(slide, CAPTURAS / "09_demo_minima.png", Inches(7.05), Inches(1.5), w=Inches(5.7))
    legenda(slide, "demo/demo_linha_minima.py rodando (dados reais do cache)", Inches(7.05), Inches(5.3), Inches(5.7))
    lista(
        slide,
        [("1", "ler CSV → filtrar período → desenhar linha: o ciclo completo do stack")],
        y=Inches(6.35), tamanho=13.5,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "pandas: ler e filtrar a TABELA BASE", 10)
    codigo(
        slide,
        "import pandas as pd\n"
        "\n"
        "base = pd.read_csv(\"cache/g4_politica_monetaria/selic_meta.csv\",\n"
        "                   parse_dates=[\"periodo\"])\n"
        "\n"
        "# filtrar período (máscara booleana)\n"
        "base = base[base[\"periodo\"] >= \"2020-01-01\"]\n"
        "\n"
        "# filtrar indicador\n"
        "so_selic = base[base[\"indicador\"] == \"Selic meta (% a.a.)\"]\n"
        "\n"
        "# ordenar por período\n"
        "base = base.sort_values(\"periodo\")",
        x=MARGEM, y=Inches(1.45), w=Inches(6.6), h=Inches(3.3), tamanho=12.5,
    )
    lista(
        slide,
        [
            "parse_dates garante que periodo é datetime (comparável com datas)",
            "A máscara booleana devolve True/False por linha; colchetes selecionam só as True",
            "Mesma sintaxe para qualquer coluna: periodo, indicador, valor",
            "As funções do projeto esperam exatamente essas 3 colunas (COLUNAS_BASE)",
        ],
        x=Inches(7.45), y=Inches(1.6), w=Inches(5.3), tamanho=14.5,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "As tabelas do grupo já prontas em código", 11)
    codigo(
        slide,
        "from conju.grupos import tabelas_de_todos\n"
        "\n"
        "todas = tabelas_de_todos()   # {nome do grupo: [Tabela, ...]}\n"
        "\n"
        "grupo4 = todas[\"Grupo 4 — Política Monetária\"]\n"
        "juros  = next(t for t in grupo4 if \"Juros\" in t.titulo)\n"
        "\n"
        "juros.titulo     # título da tabela\n"
        "juros.df         # TABELA FINAL (larga, p/ leitura)\n"
        "juros.base       # TABELA BASE (longa, p/ gráficos)\n"
        "juros.grafico    # \"linha\", \"pizza\", \"barras\" ou None\n"
        "juros.observacoes  # legendas (fonte, ajustes)",
        x=MARGEM, y=Inches(1.45), w=Inches(6.9), h=Inches(4.2), tamanho=12.5,
    )
    lista(
        slide,
        [
            "tabelas_de_todos() agrega as 22 TABELAS FINAIS dos 7 grupos",
            "Cada grupo é um módulo conju/grupos/g*.py com o mesmo contrato: baixar() e tabelas(data_ref)",
            "O dicionário devolve listas de Tabela: seleção = escolher grupo (chave) e tabela (item)",
            "next(...) pega a primeira tabela cujo título contém \"Juros\"",
        ],
        x=Inches(7.75), y=Inches(1.6), w=Inches(5.0), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Seleção interativa: st.selectbox", 12)
    codigo(
        slide,
        "grupo   = st.selectbox(\"Grupo\", list(todas))\n"
        "tabelas = todas[grupo]\n"
        "\n"
        "titulo  = st.selectbox(\"Tabela\",\n"
        "                       [t.titulo for t in tabelas])\n"
        "tabela  = next(t for t in tabelas\n"
        "               if t.titulo == titulo)",
        x=MARGEM, y=Inches(1.45), w=Inches(5.6), h=Inches(2.2), tamanho=12.5,
    )
    lista(
        slide,
        [
            "O selectbox devolve o valor escolhido pelo usuário",
            "A cada troca o script roda de novo e a tela atualiza (detalhes na Aula 2)",
        ],
        x=MARGEM, y=Inches(3.9), w=Inches(5.6), tamanho=13.5,
    )
    imagem(slide, CAPTURAS / "10_demo_selecao.png", Inches(6.5), Inches(1.45), w=Inches(6.3))
    legenda(slide, "demo/demo_selecao.py: grupo, tabela e período escolhidos na tela", Inches(6.5), Inches(5.5), Inches(6.3))

    slide = slide_vazio(prs)
    cabecalho(slide, "Filtragem: a regra do \"apenas o observado\"", 13)
    codigo(
        slide,
        "data_ref = st.date_input(\"Data de referência\",\n"
        "                         value=pd.Timestamp.today().normalize())\n"
        "\n"
        "base = tabela.base.copy()\n"
        "base = base[base[\"periodo\"] <= pd.Timestamp(data_ref)]",
        x=MARGEM, y=Inches(1.45), w=Inches(6.6), h=Inches(2.0), tamanho=12.5,
    )
    lista(
        slide,
        [
            "O painel inteiro respeita a data de referência: só observações até ela, sem inventar períodos futuros",
            "Mesma máscara booleana do slide anterior; agora <= (corte) em vez de >= (janela do gráfico)",
            "O gráfico é desenhado com o histórico recortado; a tabela final mostra os 3 últimos períodos + acumulados",
            "A natureza da variável define o acumulado (fluxo soma, variação compõe, estoque repete) - e já vem calculada nas tabelas finais",
        ],
        x=Inches(7.45), y=Inches(1.6), w=Inches(5.3), tamanho=14,
    )
    codigo(
        slide,
        "# trecho real do app.py (linha 152-153)\n"
        "base = tabela.base.copy()\n"
        "base = base[base[\"periodo\"] <= data_ref]",
        x=MARGEM, y=Inches(4.4), w=Inches(6.6), h=Inches(1.15), tamanho=12.5,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Gráfico de linha: o mínimo", 14)
    codigo(
        slide,
        "import plotly.express as px\n"
        "\n"
        "fig = px.line(base, x=\"periodo\", y=\"valor\",\n"
        "              color=\"indicador\", title=titulo)\n"
        "\n"
        "st.plotly_chart(fig)",
        x=MARGEM, y=Inches(1.45), w=Inches(5.9), h=Inches(1.9), tamanho=13,
    )
    lista(
        slide,
        [
            "px.line desenha uma linha por indicador (color agrupa)",
            "st.plotly_chart insere a figura interativa: zoom, pan e hover",
            "Três linhas de código com os dados direto da TABELA BASE",
        ],
        x=MARGEM, y=Inches(3.7), w=Inches(5.9), tamanho=14,
    )
    imagem(slide, CAPTURAS / "11_demo_selecao_grafico.png", Inches(6.8), Inches(1.45), w=Inches(6.0))
    legenda(slide, "o gráfico do demo: histórico da tabela escolhida", Inches(6.8), Inches(5.4), Inches(6.0))

    slide = slide_vazio(prs)
    cabecalho(slide, "O gráfico de linha do projeto (conju/viz.py)", 15)
    codigo(
        slide,
        "figura = px.line(df, x=\"periodo\", y=\"valor\",\n"
        "                 color=\"indicador\", title=titulo,\n"
        "                 line_shape=\"spline\")\n"
        "\n"
        "figura.update_xaxes(tickformat=\"%b\\n%Y\",\n"
        "                    gridcolor=\"#eee\")\n"
        "figura.update_yaxes(tickformat=\",.1f\")\n"
        "figura.update_traces(hovertemplate=\"%{y:,.2f}\")\n"
        "figura.update_layout(hovermode=\"x unified\")",
        x=MARGEM, y=Inches(1.45), w=Inches(5.9), h=Inches(3.1), tamanho=12,
    )
    lista(
        slide,
        [
            "Mesmo px.line, com acabamento de boletim",
            "spline suaviza; eixos e hover em pt-BR",
            "hovermode=\"x unified\": um cartão só, com todas as linhas",
            "A base longa (tabela.base) alimenta qualquer tipo de gráfico",
        ],
        x=MARGEM, y=Inches(4.9), w=Inches(5.9), tamanho=13.5,
    )
    imagem(slide, CAPTURAS / "04_grafico_selic.png", Inches(6.8), Inches(1.45), w=Inches(6.0))
    legenda(slide, "Juros - Selic meta e meta de inflação (aba Monetária)", Inches(6.8), Inches(5.4), Inches(6.0))

    slide = slide_vazio(prs)
    cabecalho(slide, "Os outros gráficos do painel", 16)
    imagem(slide, CAPTURAS / "06_grafico_pizza.png", Inches(0.65), Inches(1.5), w=Inches(5.95))
    legenda(slide, "pizza: estoque de crédito por setor (última observação)", Inches(0.65), Inches(5.35), Inches(5.95))
    imagem(slide, CAPTURAS / "05_grafico_barras.png", Inches(6.75), Inches(1.5), w=Inches(5.95))
    legenda(slide, "barras: contribuição do IPCA por grupo (negativos em vermelho)", Inches(6.75), Inches(5.35), Inches(5.95))
    lista(
        slide,
        [
            ("1", "A tabela escolhe o tipo no campo grafico (\"linha\", \"pizza\" ou \"barras\"), definido no módulo do grupo g*.py"),
        ],
        y=Inches(6.1), tamanho=13.5,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Mão na massa", 17)
    codigo(
        slide,
        "$ git clone https://github.com/rodrigoesborges/conju-python\n"
        "$ cd conju-python\n"
        "$ python -m venv .venv && . .venv/bin/activate\n"
        "$ pip install -r requirements.txt\n"
        "\n"
        "$ python -m conju baixar     # preenche o cache\n"
        "$ streamlit run app.py       # abre o painel\n"
        "\n"
        "$ streamlit run demo/demo_linha_minima.py\n"
        "$ streamlit run demo/demo_selecao.py",
        x=MARGEM, y=Inches(1.45), w=Inches(6.6), h=Inches(3.3), tamanho=12.5, shell=True,
    )
    lista(
        slide,
        [
            "Desafio 1: no demo mínimo, mude o filtro de período (ex.: 2008) e veja o eixo se ajustar",
            "Desafio 2: no demo de seleção, desenhe o gráfico da tabela do seu grupo",
            "Desafio 3: mude o tipo de gráfico de uma tabela (grafico=\"linha\" → \"barras\") no g*.py",
            "Onde apoiar: PAINEL.md (guia para iniciantes) e README.md (metodologia das tabelas)",
            "Docs: pandas (filtragem booleana), plotly (line charts), streamlit (st.plotly_chart)",
        ],
        x=Inches(7.45), y=Inches(1.6), w=Inches(5.3), tamanho=14,
    )
    lista(
        slide,
        [("1", "Próxima aula: como o Streamlit funciona por dentro e como colocar o painel no ar")],
        y=Inches(6.5), tamanho=13.5,
    )

    return prs


# --------------------------------------------------------------------------- #
# AULA 2
# --------------------------------------------------------------------------- #
def aula2(prs):
    capa(
        prs,
        "Aula 2",
        "Streamlit por dentro\ne o painel no ar",
        "O modelo mental do Streamlit, servir local e publicamente (nginx)\n"
        "e a aba Relatório com LLM",
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Roteiro", 2)
    lista(
        slide,
        [
            "1.  O modelo mental: um script comum vira site",
            "2.  A reexecução total e as duas válvulas (st.cache_data e st.session_state)",
            "3.  Estruturando a página: barra lateral, abas e AgGrid",
            "4.  Servindo localmente: porta 8501 e acesso na rede",
            "5.  Publicando na internet: nginx como proxy reverso (noção de iniciante)",
            "6.  A aba Relatório: tabelas → prompt → LLM",
            "7.  Mão na massa e recapitulando as duas aulas",
        ],
        y=Inches(1.5), tamanho=17,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Streamlit: um script comum vira site", 3)
    codigo(
        slide,
        "import streamlit as st\n"
        "\n"
        "st.title(\"Painel de Conjuntura\")\n"
        "st.caption(\"Observações até a data de referência\")\n"
        "\n"
        "st.dataframe(tabela.df)      # tabela\n"
        "st.plotly_chart(fig)         # gráfico",
        x=MARGEM, y=Inches(1.45), w=Inches(6.3), h=Inches(2.6), tamanho=13,
    )
    lista(
        slide,
        [
            "Não existe HTML escrito à mão: cada st.* desenha um elemento na página",
            "A ordem das chamadas define a ordem na tela (como print, só que na página)",
            "Rodar: streamlit run app.py - abre sozinho no navegador",
            "O painel inteiro (app.py) tem ~200 linhas: só funções e fluxo de cima a baixo",
        ],
        x=Inches(7.15), y=Inches(1.6), w=Inches(5.6), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "A regra de ouro: tudo roda de novo", 4)
    lista(
        slide,
        [
            "O script inteiro roda de novo, de cima a baixo, toda vez que você interage (clicar, mudar data, digitar)",
            "Parece desperdício, mas é o que torna o Streamlit simples: cada interação redesenha a página com o estado novo",
            "Widgets são chamadas que devolvem o valor escolhido:",
        ],
        y=Inches(1.35), tamanho=15.5,
    )
    codigo(
        slide,
        "data_ref = st.date_input(\"Data de referência\",\n"
        "                         value=pd.Timestamp.today())\n"
        "\n"
        "if st.button(\"Gerar relatório\"):   # True só no clique\n"
        "    ...",
        x=MARGEM, y=Inches(3.35), w=Inches(6.6), h=Inches(1.75), tamanho=13,
    )
    lista(
        slide,
        [
            "A ordem importa: o valor de um widget só existe a partir da linha em que ele é criado",
            "O custo de recomputar tudo a cada clique se resolve com cache (próximo slide)",
        ],
        x=Inches(7.45), y=Inches(3.5), w=Inches(5.3), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "As duas válvulas do app.py", 5)
    lista(
        slide,
        [
            "st.cache_data guarda o resultado da função; mesmos argumentos → resultado guardado (ttl=300: no máximo 5 minutos)",
            "st.session_state é um caderno que sobrevive entre reexecuções na mesma sessão do navegador",
        ],
        y=Inches(1.35), tamanho=15,
    )
    codigo(
        slide,
        "@st.cache_data(ttl=300, show_spinner=False)\n"
        "def _tabelas(data_ref_iso: str) -> dict[str, list]:\n"
        "    return tabelas_de_todos(pd.Timestamp(data_ref_iso))\n"
        "\n"
        "if \"inicializado\" not in st.session_state:\n"
        "    st.session_state.inicializado = True\n"
        "    st.session_state.resumo_download = baixar_tudo()\n"
        "\n"
        "if st.button(\"Atualizar dados (fontes oficiais)\"):\n"
        "    st.session_state.resumo_download = baixar_tudo()\n"
        "    _tabelas.clear()   # força o recálculo",
        x=MARGEM, y=Inches(2.7), w=Inches(6.9), h=Inches(3.6), tamanho=12.5,
    )
    lista(
        slide,
        [
            "_tabelas devolve o dicionário de tabelas de todos os grupos",
            "Na primeira execução com cache vazio, o painel baixa tudo e guarda o resumo",
            "O botão \"Atualizar dados\" refaz o download e limpa o cache do _tabelas",
            "Trocar a data de referência fica instantâneo: o cálculo pesado está em cache",
        ],
        x=Inches(7.75), y=Inches(2.85), w=Inches(5.0), tamanho=13.5,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Estruturando a página: lateral e abas", 6)
    codigo(
        slide,
        "ABAS = [(\"Atividade\", \"g1\"), (\"Trabalho\", \"g2\"), ...,\n"
        "        (\"Relatório\", None)]\n"
        "\n"
        "with st.sidebar:              # barra lateral\n"
        "    data_ref = st.date_input(...)\n"
        "    if st.button(\"Atualizar dados...\"):\n"
        "        ...\n"
        "\n"
        "abas = st.tabs([rotulo for rotulo, _ in ABAS])\n"
        "for indice, aba in enumerate(abas[:-1]):\n"
        "    with aba:                 # desenha dentro da aba\n"
        "        ...",
        x=MARGEM, y=Inches(1.45), w=Inches(7.9), h=Inches(3.2), tamanho=12.5,
    )
    imagem(slide, CAPTURAS / "07_sidebar.png", Inches(9.4), Inches(1.45), h=Inches(5.2), borda=True)
    lista(
        slide,
        [
            ("1", "st.tabs devolve uma lista de abas, na ordem dos rótulos; abas[:-1] exclui a última (Relatório)"),
            ("1", "O sufixo da lista ABAS (\"g1\"...) vira parte da key de cada grade, para diferenciá-las"),
        ],
        y=Inches(6.05), tamanho=13, w=Inches(8.1),
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Tabelas com AgGrid", 7)
    codigo(
        slide,
        "from st_aggrid import AgGrid, GridOptionsBuilder\n"
        "\n"
        "grade = GridOptionsBuilder.from_dataframe(df)\n"
        "grade.configure_default_column(resizable=True,\n"
        "                               filter=False)\n"
        "\n"
        "AgGrid(df, gridOptions=grade.build(),\n"
        "       theme=\"streamlit\",\n"
        "       enable_enterprise_modules=False)",
        x=MARGEM, y=Inches(1.45), w=Inches(6.3), h=Inches(2.9), tamanho=12.5,
    )
    lista(
        slide,
        [
            "Grade interativa: colunas redimensionáveis, rolagem e tema integrado ao Streamlit",
            "_tabela_exibicao formata números em pt-BR (1.234.567,89) só na exibição; os cálculos seguem com os números originais",
        ],
        x=MARGEM, y=Inches(4.6), w=Inches(6.3), tamanho=13.5,
    )
    imagem(slide, CAPTURAS / "03_tabela_juros.png", Inches(7.05), Inches(1.45), w=Inches(5.75))
    legenda(slide, "aba Monetária: tabela de juros com acumulados", Inches(7.05), Inches(5.2), Inches(5.75))

    slide = slide_vazio(prs)
    cabecalho(slide, "Servindo localmente", 8)
    codigo(
        slide,
        "$ streamlit run app.py\n"
        "  Local URL: http://localhost:8501\n"
        "\n"
        "$ streamlit run app.py --server.port 8502\n"
        "$ streamlit run app.py --server.headless true\n"
        "\n"
        "# outras máquinas da mesma rede:\n"
        "$ streamlit run app.py --server.address 0.0.0.0\n"
        "  ->  http://SEU_IP:8501",
        x=MARGEM, y=Inches(1.45), w=Inches(6.9), h=Inches(3.3), tamanho=12.5, shell=True,
    )
    lista(
        slide,
        [
            "localhost é só a sua máquina; a porta padrão do Streamlit é a 8501",
            "--server.port muda a porta; --server.headless não abre navegador (servidores)",
            "--server.address 0.0.0.0 aceita conexões de fora (liberar a porta no firewall)",
            "O comando mostra o endereço certo no terminal: é só digitar em outro aparelho",
        ],
        x=Inches(7.75), y=Inches(1.6), w=Inches(5.0), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Do localhost à internet", 9)
    lista(
        slide,
        [
            "O painel rodando na sua máquina não é visível para o mundo: localhost é privado",
            "O caminho clássico: um servidor com IP público (VPS/nuvem) rodando o Streamlit, com domínio e nginx na frente",
            "Para começar sem servidor próprio: plataformas de hospedagem (ex.: Streamlit Community Cloud, deploy direto do GitHub) ou túneis para testes",
            "A seguir, a noção essencial do caminho clássico: o proxy reverso",
        ],
        y=Inches(1.35), tamanho=15,
    )
    x = Inches(1.05)
    caixa_fluxo(slide, "Navegador\n(qualquer pessoa)", x, Inches(3.4), Inches(3.3), Inches(1.1))
    seta(slide, x + Inches(3.4), Inches(3.82))
    caixa_fluxo(slide, "nginx\nporta 80/443 (pública)\nHTTPS + domínio", x + Inches(3.75), Inches(3.4), Inches(3.3), Inches(1.1))
    seta(slide, x + Inches(7.15), Inches(3.82))
    caixa_fluxo(slide, "streamlit run app.py\n127.0.0.1:8501", x + Inches(7.5), Inches(3.4), Inches(3.3), Inches(1.1))
    legenda(slide, "https://painel.exemplo.br  →  repassa para a porta local 8501", MARGEM, Inches(5.3), CONTEUDO_W)

    slide = slide_vazio(prs)
    cabecalho(slide, "nginx como proxy reverso (noção)", 10)
    lista(
        slide,
        [
            "nginx fica na frente: recebe as conexões na porta pública (80/443) e repassa para o Streamlit na 8501",
            "Configuração mínima (arquivo do site no servidor):",
        ],
        y=Inches(1.35), tamanho=15,
    )
    codigo(
        slide,
        "server {\n"
        "    listen 80;\n"
        "    server_name painel.exemplo.br;\n"
        "\n"
        "    location / {\n"
        "        proxy_pass http://127.0.0.1:8501;\n"
        "        proxy_http_version 1.1;\n"
        "\n"
        "        # obrigatório: o Streamlit usa WebSockets\n"
        "        proxy_set_header Upgrade $http_upgrade;\n"
        "        proxy_set_header Connection \"upgrade\";\n"
        "    }\n"
        "}",
        x=MARGEM, y=Inches(2.55), w=Inches(6.9), h=Inches(3.7), tamanho=12,
    )
    lista(
        slide,
        [
            "Sem os headers Upgrade a página abre \"cinza\", sem conectar",
            "Bônus do proxy: HTTPS (certbot), domínio amigável e várias apps na mesma máquina",
            "Para a aula, fica a noção: nginx é o porteiro que repassa a porta 80/443 para a 8501",
        ],
        x=Inches(7.75), y=Inches(2.7), w=Inches(5.0), tamanho=13.5,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "A aba Relatório: o que ela faz", 11)
    lista(
        slide,
        [
            "Bônus minimalista do painel: as TABELAS FINAIS (até a data de referência) entram como contexto de um prompt",
            "O modelo devolve o texto de abertura de um boletim de conjuntura (4 blocos + destaques)",
            "Funciona com qualquer endpoint OpenAI-compatível: URL base, modelo e chave informados na própria aba",
            "Exemplo: https://llm.grupo.pro.br/v1 com o modelo ipeagpt",
        ],
        y=Inches(1.35), tamanho=15,
    )
    imagem(slide, CAPTURAS / "08_relatorio.png", Inches(3.25), Inches(2.75), w=Inches(6.8))
    legenda(slide, "aba Relatório: configuração do modelo (endpoint, modelo e chave)", Inches(3.25), Inches(7.05), Inches(6.8))

    slide = slide_vazio(prs)
    cabecalho(slide, "Como o contexto é montado (conju/relatorio.py)", 12)
    codigo(
        slide,
        "def contexto(tabelas_por_grupo, data_ref=None) -> str:\n"
        "    partes = [\"Dados de conjuntura (TABELAS FINAIS...)\"]\n"
        "    for nome_grupo, tabelas in tabelas_por_grupo.items():\n"
        "        blocos = [f\"## {nome_grupo}\"]\n"
        "        for tabela in tabelas:\n"
        "            blocos.append(f\"### {tabela.titulo}\")\n"
        "            blocos.append(_tabela_markdown(tabela.df))\n"
        "    return \"\\n\\n\".join(partes)\n"
        "\n"
        "# _tabela_markdown: df.to_markdown() truncada\n"
        "# (primeiras + últimas linhas) p/ caber no prompt",
        x=MARGEM, y=Inches(1.45), w=Inches(6.9), h=Inches(3.9), tamanho=12,
    )
    lista(
        slide,
        [
            "Cada tabela final vira um bloco markdown: título + tabela + observações",
            "Tabelas longas são truncadas (primeiras e últimas linhas)",
            "O contexto inteiro viaja como mensagem de usuário no próximo slide",
            "A data de referência entra no contexto para o modelo citá-la",
        ],
        x=Inches(7.75), y=Inches(1.6), w=Inches(5.0), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "A chamada ao modelo", 13)
    codigo(
        slide,
        "cliente = OpenAI(base_url=base_url, api_key=api_key)\n"
        "\n"
        "resposta = cliente.chat.completions.create(\n"
        "    model=modelo,\n"
        "    temperature=0.2,\n"
        "    messages=[\n"
        "      {\"role\": \"system\", \"content\": PROMPT_SISTEMA},\n"
        "      {\"role\": \"user\", \"content\": contexto(todas)},\n"
        "    ],\n"
        ")\n"
        "texto = resposta.choices[0].message.content",
        x=MARGEM, y=Inches(1.45), w=Inches(6.9), h=Inches(3.3), tamanho=12.5,
    )
    lista(
        slide,
        [
            "PROMPT_SISTEMA: \"analista de conjuntura... use APENAS os dados fornecidos; nunca invente valores, datas ou tendências\"",
            "Estrutura pedida: 4 blocos (Atividade, Inflação e juros, Fiscal, Externo e global) + linha de Destaques",
            "temperatura=0.2 mantém o texto sóbrio e próximo dos dados",
            "Import do openai é tardio: só carrega quando o bônus é usado",
        ],
        x=Inches(7.75), y=Inches(1.6), w=Inches(5.0), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "A chave nunca é gravada", 14)
    codigo(
        slide,
        "chave = st.text_input(\"Chave da API (API key)\",\n"
        "                      type=\"password\")\n"
        "\n"
        "try:\n"
        "    texto = gerar_relatorio(todas, base_url=base_url,\n"
        "                            api_key=chave, modelo=modelo)\n"
        "    st.markdown(texto)\n"
        "except Exception as exc:\n"
        "    st.error(f\"Falha ao chamar o modelo: {exc}\")",
        x=MARGEM, y=Inches(1.45), w=Inches(6.9), h=Inches(2.9), tamanho=12.5,
    )
    lista(
        slide,
        [
            "type=\"password\" esconde a chave na tela",
            "Ela existe só em memória: não vai para arquivo, cache ou log",
            "try/except mostra um erro limpo (sem chave, sem internet) em vez de derrubar o painel",
            "A URL e o modelo ficam num st.expander, com valores padrão em conju/config.py",
        ],
        x=Inches(7.75), y=Inches(1.6), w=Inches(5.0), tamanho=14,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Mão na massa", 15)
    lista(
        slide,
        [
            "Rode o painel e explore a aba Relatório (é preciso uma chave válida para gerar o texto)",
            "Mude a data de referência e veja tabelas e gráficos sendo recortados em tempo real",
            "Clique em \"Atualizar dados\" e observe o resumo na lateral (st.session_state + _tabelas.clear())",
            "Desafio: sirva o painel na sua rede local (--server.address 0.0.0.0) e acesse de outro aparelho",
            "Para casa: ler PAINEL.md (seções 3 a 6), o passeio guiado pelo app.py",
        ],
        y=Inches(1.5), tamanho=16,
    )

    slide = slide_vazio(prs)
    cabecalho(slide, "Recapitulando as duas aulas", 16)
    lista(
        slide,
        [
            "Aula 1: tabelas do projeto (BASE longa e FINAL larga), seleção e filtragem com pandas, gráfico de linha com Plotly",
            "Aula 2: modelo mental do Streamlit (reexecução, cache, session_state), AgGrid, servir local e público com nginx, relatório via LLM",
            "O projeto continua aberto: novas tabelas entram pelo módulo do grupo (baixar + salvar_cache + Tabela) sem tocar no app.py",
            "Onde continuar: github.com/rodrigoesborges/conju-python - README.md (metodologia) e PAINEL.md (guia)",
            "Documentação: docs.streamlit.io - pandas.pydata.org - plotly.com/python",
        ],
        y=Inches(1.5), tamanho=16,
    )

    return prs


def main():
    aula1(nova_apresentacao()).save(RAIZ / "Aula_1_tabelas_e_graficos.pptx")
    aula2(nova_apresentacao()).save(RAIZ / "Aula_2_streamlit_publicacao_relatorio.pptx")
    print("gerados: Aula_1_tabelas_e_graficos.pptx e Aula_2_streamlit_publicacao_relatorio.pptx")


if __name__ == "__main__":
    main()
