# -*- coding: utf-8 -*-
"""Gera um único HTML autocontido com os slides das Aulas 1 e 2.

As capturas de tela do painel são embutidas em base64; a navegação é por
teclado (setas), botões, toque e âncora #n. Duplo clique alterna tela cheia.
"""
import base64
import html
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAPTURAS = RAIZ / "demo" / "capturas"
SAIDA = RAIZ / "Slides_Aulas_1_e_2.html"


def _b64(nome):
    return "data:image/png;base64," + base64.b64encode((CAPTURAS / nome).read_bytes()).decode()


def esc(texto):
    return html.escape(texto, quote=False)


def lst(itens, tamanho=19, recuo=False):
    lis = []
    for item in itens:
        nivel, texto = (0, item) if isinstance(item, str) else item
        nivel = int(nivel)
        classe = "sub" if nivel else ""
        rotulo, resto = texto, ""
        if nivel == 0 and ": " in texto[:60]:
            rotulo, resto = texto.split(": ", 1)
            if len(rotulo) > 34:
                rotulo, resto = texto, ""
        corpo = f"<b>{esc(rotulo)}</b>{esc(resto)}" if resto else esc(rotulo)
        lis.append(f'<li class="{classe}">{corpo}</li>')
    return f'<ul class="lista" style="font-size:{tamanho}px">{"".join(lis)}</ul>'


def _linha_codigo(linha):
    tira = linha.strip()
    if not tira:
        return "&nbsp;"
    if tira.startswith("#"):
        return f'<span class="comentario">{esc(linha)}</span>'
    if tira.startswith("$"):
        resto = linha[2:] if linha.startswith("$ ") else linha[1:]
        return f'<span class="prompt">$ </span>{esc(resto)}'
    if " #" in linha:
        antes, comentario = linha.split(" #", 1)
        return f'{esc(antes)}<span class="comentario"> #{esc(comentario)}</span>'
    return esc(linha)


def cod(linhas, tamanho=16):
    corpo = "\n".join(_linha_codigo(linha) for linha in linhas)
    return f'<pre class="codigo" style="font-size:{tamanho}px">{corpo}</pre>'


def fig(nome, legenda=None, max_altura=430):
    img = f'<img src="{_b64(nome)}" style="max-height:{max_altura}px" alt="{esc(legenda or nome)}">'
    cap = f"<figcaption>{esc(legenda)}</figcaption>" if legenda else ""
    return f'<figure class="imagem">{img}{cap}</figure>'


def tab(dados, verde=()):
    linhas = []
    for r, linha in enumerate(dados):
        if r == 0:
            celulas = "".join(f"<th>{esc(c)}</th>" for c in linha)
        else:
            tds = []
            for c, valor in enumerate(linha):
                classe = ' class="verde"' if (r, c) in verde else ""
                tds.append(f"<td{classe}>{esc(valor)}</td>")
            celulas = "".join(tds)
        linhas.append(f"<tr>{celulas}</tr>")
    return f'<table class="tabela">{"".join(linhas)}</table>'


def fluxo(caixas):
    partes = []
    for i, caixa in enumerate(caixas):
        linhas = caixa.split("\n")
        titulo = esc(linhas[0])
        resto = "".join(f"<br>{esc(l)}" for l in linhas[1:])
        partes.append(f'<div class="caixa"><b>{titulo}</b>{resto}</div>')
        if i < len(caixas) - 1:
            partes.append('<div class="seta">➔</div>')
    return f'<div class="fluxo">{"".join(partes)}</div>'


def nota(texto):
    return f'<p class="nota">{esc(texto)}</p>'


def colunas(esq, direita, razao=53):
    pe = int(razao)
    pd = 100 - pe
    return f'<div class="colunas"><div style="flex:{pe} 1 0">{esq}</div><div style="flex:{pd} 1 0">{direita}</div></div>'


def mini_tabela(dados):
    return tab(dados)


SLIDES = []


def capa(aula, titulo, subtitulo):
    SLIDES.append(
        {
            "aula": aula,
            "capa": True,
            "html": (
                f'<div class="cap-rotulo">AULA {aula}</div>'
                f'<h1>{titulo}</h1>'
                f'<div class="cap-subtitulo">{subtitulo}</div>'
                f'<div class="cap-rodape">github.com/rodrigoesborges/conju-python &nbsp;·&nbsp; ABP Introdução à Programação 1 · UnDF</div>'
            ),
        }
    )


def slide(aula, titulo, corpo):
    SLIDES.append(
        {
            "aula": aula,
            "capa": False,
            "titulo": titulo,
            "html": corpo,
        }
    )


# --------------------------------------------------------------------------- #
# AULA 1
# --------------------------------------------------------------------------- #
capa(
    1,
    "Tabelas e gráficos de conjuntura<br>com o stack do projeto",
    "Seleção e filtragem das tabelas dos grupos e o gráfico de linha<br>com pandas + Plotly + Streamlit",
)

slide(
    1,
    "Roteiro",
    lst(
        [
            "1.&nbsp; O projeto conju-python e o fluxo de dados (do cache de CSVs à tela)",
            "2.&nbsp; O stack escolhido: pandas + Plotly + Streamlit (+ streamlit-aggrid)",
            "3.&nbsp; Por que Streamlit? comparação com Dash, Shiny e Panel",
            "4.&nbsp; Seleção de tabelas: do conjunto gerado pelo grupo até uma tabela",
            "5.&nbsp; Filtragem de períodos: a regra do \u201capenas o observado\u201d",
            "6.&nbsp; Gráfico de linha: do mínimo (7 linhas) ao padrão do projeto",
            "7.&nbsp; Mão na massa: rodar o painel, os demos e o desafio do seu grupo",
        ],
        tamanho=20,
    ),
)

slide(
    1,
    "O projeto: painel de conjuntura em Python",
    colunas(
        lst(
            [
                "Painel construído a partir das tabelas produzidas pelos grupos de alunos",
                "8 abas: 7 grupos (Atividade, Trabalho, Fiscal, Monetária, Externo, América Latina, Geopolítica) + Relatório",
                "Fontes oficiais: BCB/SGS, IBGE/SIDRA, Ipeadata, Banco Mundial, BIS, DBnomics",
                "37 CSVs no cache (TABELA BASE) alimentam 22 TABELAS FINAIS",
                "Roda com streamlit run app.py; lê o cache local e só volta às APIs no botão \u201cAtualizar dados\u201d",
            ],
            tamanho=16,
        ),
        fig("01_painel_atividade.png", "streamlit run app.py - aba Atividade (dados reais)", 400),
    ),
)

slide(
    1,
    "O fluxo de dados do projeto",
    fluxo(
        [
            "APIs oficiais\nBCB · IBGE · BM · BIS",
            "conju/dados.py\nbaixar() + retries",
            "cache/*.csv\nTABELA BASE (longa)",
            "conju/grupos/g*.py\ntabelas(data_ref)",
            "app.py\nAgGrid + Plotly",
        ]
    )
    + lst(
        [
            "O painel não conversa com as APIs em tempo real: ele lê os CSVs do cache/ (uma subpasta por grupo)",
            "tabelas(data_ref) aplica a metodologia do README: acumulados (TI1/TI2) e TABELA FINAL (últimos períodos)",
            "Falha em uma fonte não derruba as demais: o resumo de status aparece na barra lateral",
        ],
        tamanho=17,
    )
    + nota("python -m conju baixar  preenche o cache; o botão \u201cAtualizar dados\u201d refaz o download"),
)

slide(
    1,
    "A TABELA BASE: formato longo, 3 colunas",
    lst(
        [
            "Toda tabela do grupo vira um CSV com periodo | indicador | valor",
            "Uma linha por período × indicador: é o formato ideal para filtrar e desenhar",
            "Exemplo real: cache/g4_politica_monetaria/selic_meta.csv",
        ],
        tamanho=17,
    )
    + '<div style="width:640px">'
    + mini_tabela(
        [
            ["periodo", "indicador", "valor"],
            ["2026-10-01", "Selic meta (% a.a.)", "13.75"],
            ["2026-11-01", "Selic meta (% a.a.)", "13.75"],
            ["2026-12-01", "Selic meta (% a.a.)", "13.75"],
        ]
    )
    + "</div>"
    + lst(
        [
            ("1", "A TABELA FINAL (a que aparece no painel) é o oposto: larga, com linhas = indicadores e colunas = últimos períodos + acumulados"),
            ("1", "Base longa alimenta gráficos; tabela final serve para ler - o painel usa as duas (campos df e base da Tabela)"),
        ],
        tamanho=15,
    ),
)

slide(
    1,
    "O stack do projeto",
    lst(
        [
            "pandas: leitura, filtragem e transformação dos dados (TABELA BASE → acumulados → TABELA FINAL)",
            "Plotly: gráficos interativos (linha, pizza, barras) com zoom e hover",
            "Streamlit: transforma o script Python em site - sem HTML, sem CSS, sem callbacks",
            "streamlit-aggrid: tabelas em grade interativa (redimensionar colunas, rolar)",
            "Tudo em português brasileiro: títulos, eixos, meses abreviados e estilo sóbrio de boletim",
            "Instalação: pip install -r requirements.txt (pandas, streamlit, plotly, streamlit-aggrid, openai...)",
        ],
        tamanho=19,
    ),
)

slide(
    1,
    "Comparação rápida: 4 plataformas de dashboards em Python",
    tab(
        [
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
        ],
        verde={(3, 1), (3, 2), (3, 3), (3, 4)},
    )
    + nota("Escolha do projeto: Streamlit - critério central foi facilidade para iniciantes"),
)

slide(
    1,
    "Por que Streamlit?",
    lst(
        [
            "Para quem começa, ganha disparado: script comum (import pandas → st.plotly_chart) e já tem dashboard rodando com streamlit run app.py",
            "Zero callbacks, zero HTML - cada elemento é uma chamada de função na ordem em que aparece",
            "A desvantagem (reexecução total do script, performance em apps muito grandes) só aparece tardiamente",
            "O modelo mental migra fácil depois para Dash ou Shiny se o app crescer",
            "Shiny seria a escolha se o peso fosse proximidade com R; o critério central foi facilidade para iniciantes",
            "Também é o que tem mais tutoriais e comunidade em português",
            "Stack sugerida para começar: pandas + plotly + streamlit + streamlit-aggrid - em ~30 linhas já há um painel funcional com dados do SIDRA/Novo CAGED",
        ],
        tamanho=17.5,
    ),
)

slide(
    1,
    "O painel mínimo: 10 linhas",
    colunas(
        cod(
            [
                "import pandas as pd",
                "import plotly.express as px",
                "import streamlit as st",
                "",
                'st.title("Selic - meta (% a.a.)")',
                "",
                "base = pd.read_csv(",
                '    "cache/g4_politica_monetaria/selic_meta.csv",',
                '    parse_dates=["periodo"])',
                'base = base[base["periodo"] >= "2020-01-01"]',
                "",
                'st.plotly_chart(px.line(base, x="periodo", y="valor",',
                '                        title="Taxa Selic meta"))',
            ],
            tamanho=15.5,
        ),
        fig("09_demo_minima.png", "demo/demo_linha_minima.py rodando (dados reais do cache)", 380),
    )
    + lst([("1", "ler CSV → filtrar período → desenhar linha: o ciclo completo do stack")], tamanho=15),
)

slide(
    1,
    "pandas: ler e filtrar a TABELA BASE",
    colunas(
        cod(
            [
                "import pandas as pd",
                "",
                'base = pd.read_csv("cache/g4_politica_monetaria/selic_meta.csv",',
                '                   parse_dates=["periodo"])',
                "",
                "# filtrar período (máscara booleana)",
                'base = base[base["periodo"] >= "2020-01-01"]',
                "",
                "# filtrar indicador",
                'so_selic = base[base["indicador"] == "Selic meta (% a.a.)"]',
                "",
                "# ordenar por período",
                'base = base.sort_values("periodo")',
            ],
            tamanho=15.5,
        ),
        lst(
            [
                "parse_dates garante que periodo é datetime (comparável com datas)",
                "A máscara booleana devolve True/False por linha; colchetes selecionam só as True",
                "Mesma sintaxe para qualquer coluna: periodo, indicador, valor",
                "As funções do projeto esperam exatamente essas 3 colunas (COLUNAS_BASE)",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    1,
    "As tabelas do grupo já prontas em código",
    colunas(
        cod(
            [
                "from conju.grupos import tabelas_de_todos",
                "",
                "todas = tabelas_de_todos()   # {grupo: [Tabela, ...]}",
                "",
                'grupo4 = todas["Grupo 4 — Política Monetária"]',
                'juros  = next(t for t in grupo4 if "Juros" in t.titulo)',
                "",
                "juros.titulo       # título da tabela",
                "juros.df           # TABELA FINAL (larga, p/ leitura)",
                "juros.base         # TABELA BASE (longa, p/ gráficos)",
                'juros.grafico      # "linha", "pizza", "barras" ou None',
                "juros.observacoes  # legendas (fonte, ajustes)",
            ],
            tamanho=15.5,
        ),
        lst(
            [
                "tabelas_de_todos() agrega as 22 TABELAS FINAIS dos 7 grupos",
                "Cada grupo é um módulo conju/grupos/g*.py com o mesmo contrato: baixar() e tabelas(data_ref)",
                "O dicionário devolve listas de Tabela: seleção = escolher grupo (chave) e tabela (item)",
                'next(...) pega a primeira tabela cujo título contém "Juros"',
            ],
            tamanho=16,
        ),
    ),
)

slide(
    1,
    "Seleção interativa: st.selectbox",
    colunas(
        cod(
            [
                'grupo   = st.selectbox("Grupo", list(todas))',
                "tabelas = todas[grupo]",
                "",
                'titulo  = st.selectbox("Tabela",',
                "                       [t.titulo for t in tabelas])",
                "tabela  = next(t for t in tabelas",
                "               if t.titulo == titulo)",
            ],
            tamanho=15.5,
        )
        + lst(
            [
                "O selectbox devolve o valor escolhido pelo usuário",
                "A cada troca o script roda de novo e a tela atualiza (detalhes na Aula 2)",
            ],
            tamanho=15,
        ),
        fig("10_demo_selecao.png", "demo/demo_selecao.py: grupo, tabela e período escolhidos na tela", 400),
    ),
)

slide(
    1,
    'Filtragem: a regra do "apenas o observado"',
    colunas(
        cod(
            [
                'data_ref = st.date_input("Data de referência",',
                "                         value=pd.Timestamp.today().normalize())",
                "",
                "base = tabela.base.copy()",
                'base = base[base["periodo"] <= pd.Timestamp(data_ref)]',
            ],
            tamanho=15.5,
        )
        + cod(
            [
                "# trecho real do app.py (linhas 152-153)",
                "base = tabela.base.copy()",
                'base = base[base["periodo"] <= data_ref]',
            ],
            tamanho=15.5,
        ),
        lst(
            [
                "O painel inteiro respeita a data de referência: só observações até ela, sem inventar períodos futuros",
                "Mesma máscara booleana do slide anterior; agora &lt;= (corte) em vez de &gt;= (janela do gráfico)",
                "O gráfico é desenhado com o histórico recortado; a tabela final mostra os 3 últimos períodos + acumulados",
                "A natureza da variável define o acumulado (fluxo soma, variação compõe, estoque repete) - e já vem calculada nas tabelas finais",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    1,
    "Gráfico de linha: o mínimo",
    colunas(
        cod(
            [
                "import plotly.express as px",
                "",
                'fig = px.line(base, x="periodo", y="valor",',
                '              color="indicador", title=titulo)',
                "",
                "st.plotly_chart(fig)",
            ],
            tamanho=15.5,
        )
        + lst(
            [
                "px.line desenha uma linha por indicador (color agrupa)",
                "st.plotly_chart insere a figura interativa: zoom, pan e hover",
                "Três linhas de código com os dados direto da TABELA BASE",
            ],
            tamanho=15,
        ),
        fig("11_demo_selecao_grafico.png", "o gráfico do demo: histórico da tabela escolhida", 400),
    ),
)

slide(
    1,
    "O gráfico de linha do projeto (conju/viz.py)",
    colunas(
        cod(
            [
                "figura = px.line(df, x=\"periodo\", y=\"valor\",",
                "                 color=\"indicador\", title=titulo,",
                '                 line_shape="spline")',
                "",
                'figura.update_xaxes(tickformat="%b\\n%Y",',
                '                    gridcolor="#eee")',
                'figura.update_yaxes(tickformat=",.1f")',
                'figura.update_traces(hovertemplate="%{y:,.2f}")',
                'figura.update_layout(hovermode="x unified")',
            ],
            tamanho=15,
        )
        + lst(
            [
                "Mesmo px.line, com acabamento de boletim",
                "spline suaviza; eixos e hover em pt-BR",
                'hovermode="x unified": um cartão só, com todas as linhas',
                "A base longa (tabela.base) alimenta qualquer tipo de gráfico",
            ],
            tamanho=15,
        ),
        fig("04_grafico_selic.png", "Juros - Selic meta e meta de inflação (aba Monetária)", 400),
    ),
)

slide(
    1,
    "Os outros gráficos do painel",
    '<div class="duasfig">'
    + fig("06_grafico_pizza.png", "pizza: estoque de crédito por setor (última observação)", 360)
    + fig("05_grafico_barras.png", "barras: contribuição do IPCA por grupo (negativos em vermelho)", 360)
    + "</div>"
    + lst(
        [("1", 'A tabela escolhe o tipo no campo grafico ("linha", "pizza" ou "barras"), definido no módulo do grupo g*.py')],
        tamanho=15,
    ),
)

slide(
    1,
    "Mão na massa",
    colunas(
        cod(
            [
                "git clone https://github.com/rodrigoesborges/conju-python",
                "cd conju-python",
                "python -m venv .venv && . .venv/bin/activate",
                "pip install -r requirements.txt",
                "",
                "python -m conju baixar     # preenche o cache",
                "streamlit run app.py       # abre o painel",
                "",
                "streamlit run demo/demo_linha_minima.py",
                "streamlit run demo/demo_selecao.py",
            ],
            tamanho=15,
        ),
        lst(
            [
                "Desafio 1: no demo mínimo, mude o filtro de período (ex.: 2008) e veja o eixo se ajustar",
                "Desafio 2: no demo de seleção, desenhe o gráfico da tabela do seu grupo",
                'Desafio 3: mude o tipo de gráfico de uma tabela (grafico="linha" → "barras") no g*.py',
                "Onde apoiar: PAINEL.md (guia para iniciantes) e README.md (metodologia das tabelas)",
                "Docs: pandas (filtragem booleana), plotly (line charts), streamlit (st.plotly_chart)",
            ],
            tamanho=15.5,
        ),
    )
    + lst([("1", "Próxima aula: como o Streamlit funciona por dentro e como colocar o painel no ar")], tamanho=15),
)

# --------------------------------------------------------------------------- #
# AULA 2
# --------------------------------------------------------------------------- #
capa(
    2,
    "Streamlit por dentro<br>e o painel no ar",
    "O modelo mental do Streamlit, servir local e publicamente (nginx)<br>e a aba Relatório com LLM",
)

slide(
    2,
    "Roteiro",
    lst(
        [
            "1.&nbsp; O modelo mental: um script comum vira site",
            "2.&nbsp; A reexecução total e as duas válvulas (st.cache_data e st.session_state)",
            "3.&nbsp; Estruturando a página: barra lateral, abas e AgGrid",
            "4.&nbsp; Servindo localmente: porta 8501 e acesso na rede",
            "5.&nbsp; Publicando na internet: nginx como proxy reverso (noção de iniciante)",
            "6.&nbsp; A aba Relatório: tabelas → prompt → LLM",
            "7.&nbsp; Mão na massa e recapitulando as duas aulas",
        ],
        tamanho=20,
    ),
)

slide(
    2,
    "Streamlit: um script comum vira site",
    colunas(
        cod(
            [
                "import streamlit as st",
                "",
                'st.title("Painel de Conjuntura")',
                'st.caption("Observações até a data de referência")',
                "",
                "st.dataframe(tabela.df)      # tabela",
                "st.plotly_chart(fig)         # gráfico",
            ],
            tamanho=15.5,
        ),
        lst(
            [
                "Não existe HTML escrito à mão: cada st.* desenha um elemento na página",
                "A ordem das chamadas define a ordem na tela (como print, só que na página)",
                "Rodar: streamlit run app.py - abre sozinho no navegador",
                "O painel inteiro (app.py) tem ~200 linhas: só funções e fluxo de cima a baixo",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    2,
    "A regra de ouro: tudo roda de novo",
    lst(
        [
            "O script inteiro roda de novo, de cima a baixo, toda vez que você interage (clicar, mudar data, digitar)",
            "Parece desperdício, mas é o que torna o Streamlit simples: cada interação redesenha a página com o estado novo",
            "Widgets são chamadas que devolvem o valor escolhido:",
        ],
        tamanho=17,
    )
    + colunas(
        cod(
            [
                'data_ref = st.date_input("Data de referência",',
                "                         value=pd.Timestamp.today())",
                "",
                'if st.button("Gerar relatório"):   # True só no clique',
                "    ...",
            ],
            tamanho=15.5,
        ),
        lst(
            [
                "A ordem importa: o valor de um widget só existe a partir da linha em que ele é criado",
                "O custo de recomputar tudo a cada clique se resolve com cache (próximo slide)",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    2,
    "As duas válvulas do app.py",
    lst(
        [
            "st.cache_data guarda o resultado da função; mesmos argumentos → resultado guardado (ttl=300: no máximo 5 minutos)",
            "st.session_state é um caderno que sobrevive entre reexecuções na mesma sessão do navegador",
        ],
        tamanho=16.5,
    )
    + colunas(
        cod(
            [
                "@st.cache_data(ttl=300, show_spinner=False)",
                "def _tabelas(data_ref_iso: str) -> dict[str, list]:",
                "    return tabelas_de_todos(pd.Timestamp(data_ref_iso))",
                "",
                'if "inicializado" not in st.session_state:',
                "    st.session_state.inicializado = True",
                "    st.session_state.resumo_download = baixar_tudo()",
                "",
                'if st.button("Atualizar dados (fontes oficiais)"):',
                "    st.session_state.resumo_download = baixar_tudo()",
                "    _tabelas.clear()   # força o recálculo",
            ],
            tamanho=15,
        ),
        lst(
            [
                "_tabelas devolve o dicionário de tabelas de todos os grupos",
                "Na primeira execução com cache vazio, o painel baixa tudo e guarda o resumo",
                'O botão "Atualizar dados" refaz o download e limpa o cache do _tabelas',
                "Trocar a data de referência fica instantâneo: o cálculo pesado está em cache",
            ],
            tamanho=15.5,
        ),
    ),
)

slide(
    2,
    "Estruturando a página: lateral e abas",
    colunas(
        cod(
            [
                'ABAS = [("Atividade", "g1"), ("Trabalho", "g2"), ...,',
                '        ("Relatório", None)]',
                "",
                "with st.sidebar:              # barra lateral",
                "    data_ref = st.date_input(...)",
                '    if st.button("Atualizar dados..."):',
                "        ...",
                "",
                "abas = st.tabs([rotulo for rotulo, _ in ABAS])",
                "for indice, aba in enumerate(abas[:-1]):",
                "    with aba:                 # desenha dentro da aba",
                "        ...",
            ],
            tamanho=15,
        ),
        fig("07_sidebar.png", None, 500),
    )
    + lst(
        [
            ("1", "st.tabs devolve uma lista de abas, na ordem dos rótulos; abas[:-1] exclui a última (Relatório)"),
            ("1", 'O sufixo da lista ABAS ("g1"...) vira parte da key de cada grade, para diferenciá-las'),
        ],
        tamanho=15,
    ),
)

slide(
    2,
    "Tabelas com AgGrid",
    colunas(
        cod(
            [
                "from st_aggrid import AgGrid, GridOptionsBuilder",
                "",
                "grade = GridOptionsBuilder.from_dataframe(df)",
                "grade.configure_default_column(resizable=True,",
                "                               filter=False)",
                "",
                "AgGrid(df, gridOptions=grade.build(),",
                '       theme="streamlit",',
                "       enable_enterprise_modules=False)",
            ],
            tamanho=15,
        )
        + lst(
            [
                "Grade interativa: colunas redimensionáveis, rolagem e tema integrado ao Streamlit",
                "_tabela_exibicao formata números em pt-BR (1.234.567,89) só na exibição; os cálculos seguem com os números originais",
            ],
            tamanho=15,
        ),
        fig("03_tabela_juros.png", "aba Monetária: tabela de juros com acumulados", 380),
    ),
)

slide(
    2,
    "Servindo localmente",
    colunas(
        cod(
            [
                "streamlit run app.py",
                "  Local URL: http://localhost:8501",
                "",
                "streamlit run app.py --server.port 8502",
                "streamlit run app.py --server.headless true",
                "",
                "# outras máquinas da mesma rede:",
                "streamlit run app.py --server.address 0.0.0.0",
                "  ->  http://SEU_IP:8501",
            ],
            tamanho=15,
        ),
        lst(
            [
                "localhost é só a sua máquina; a porta padrão do Streamlit é a 8501",
                "--server.port muda a porta; --server.headless não abre navegador (servidores)",
                "--server.address 0.0.0.0 aceita conexões de fora (liberar a porta no firewall)",
                "O comando mostra o endereço certo no terminal: é só digitar em outro aparelho",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    2,
    "Do localhost à internet",
    lst(
        [
            "O painel rodando na sua máquina não é visível para o mundo: localhost é privado",
            "O caminho clássico: um servidor com IP público (VPS/nuvem) rodando o Streamlit, com domínio e nginx na frente",
            "Para começar sem servidor próprio: plataformas de hospedagem (ex.: Streamlit Community Cloud, deploy direto do GitHub) ou túneis para testes",
            "A seguir, a noção essencial do caminho clássico: o proxy reverso",
        ],
        tamanho=16.5,
    )
    + fluxo(
        [
            "Navegador\n(qualquer pessoa)",
            "nginx\nporta 80/443 (pública)\nHTTPS + domínio",
            "streamlit run app.py\n127.0.0.1:8501",
        ]
    )
    + nota("https://painel.exemplo.br  →  repassa para a porta local 8501"),
)

slide(
    2,
    "nginx como proxy reverso (noção)",
    lst(
        [
            "nginx fica na frente: recebe as conexões na porta pública (80/443) e repassa para o Streamlit na 8501",
            "Configuração mínima (arquivo do site no servidor):",
        ],
        tamanho=16.5,
    )
    + colunas(
        cod(
            [
                "server {",
                "    listen 80;",
                "    server_name painel.exemplo.br;",
                "",
                "    location / {",
                "        proxy_pass http://127.0.0.1:8501;",
                "        proxy_http_version 1.1;",
                "",
                "        # obrigatório: o Streamlit usa WebSockets",
                "        proxy_set_header Upgrade $http_upgrade;",
                '        proxy_set_header Connection "upgrade";',
                "    }",
                "}",
            ],
            tamanho=14.5,
        ),
        lst(
            [
                'Sem os headers Upgrade a página abre "cinza", sem conectar',
                "Bônus do proxy: HTTPS (certbot), domínio amigável e várias apps na mesma máquina",
                "Para a aula, fica a noção: nginx é o porteiro que repassa a porta 80/443 para a 8501",
            ],
            tamanho=15.5,
        ),
    ),
)

slide(
    2,
    "A aba Relatório: o que ela faz",
    lst(
        [
            "Bônus minimalista do painel: as TABELAS FINAIS (até a data de referência) entram como contexto de um prompt",
            "O modelo devolve o texto de abertura de um boletim de conjuntura (4 blocos + destaques)",
            "Funciona com qualquer endpoint OpenAI-compatível: URL base, modelo e chave informados na própria aba",
            "Exemplo: https://llm.grupo.pro.br/v1 com o modelo ipeagpt",
        ],
        tamanho=16.5,
    )
    + '<div style="text-align:center">'
    + fig("08_relatorio.png", "aba Relatório: configuração do modelo (endpoint, modelo e chave)", 330)
    + "</div>",
)

slide(
    2,
    "Como o contexto é montado (conju/relatorio.py)",
    colunas(
        cod(
            [
                "def contexto(tabelas_por_grupo, data_ref=None) -> str:",
                '    partes = ["Dados de conjuntura (TABELAS FINAIS...)"]',
                "    for nome_grupo, tabelas in tabelas_por_grupo.items():",
                '        blocos = [f"## {nome_grupo}"]',
                "        for tabela in tabelas:",
                '            blocos.append(f"### {tabela.titulo}")',
                "            blocos.append(_tabela_markdown(tabela.df))",
                '    return "\\n\\n".join(partes)',
                "",
                "# _tabela_markdown: df.to_markdown() truncada",
                "# (primeiras + últimas linhas) p/ caber no prompt",
            ],
            tamanho=15,
        ),
        lst(
            [
                "Cada tabela final vira um bloco markdown: título + tabela + observações",
                "Tabelas longas são truncadas (primeiras e últimas linhas)",
                "O contexto inteiro viaja como mensagem de usuário no próximo slide",
                "A data de referência entra no contexto para o modelo citá-la",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    2,
    "A chamada ao modelo",
    colunas(
        cod(
            [
                "cliente = OpenAI(base_url=base_url, api_key=api_key)",
                "",
                "resposta = cliente.chat.completions.create(",
                "    model=modelo,",
                "    temperature=0.2,",
                "    messages=[",
                '      {"role": "system", "content": PROMPT_SISTEMA},',
                '      {"role": "user", "content": contexto(todas)},',
                "    ],",
                ")",
                "texto = resposta.choices[0].message.content",
            ],
            tamanho=15,
        ),
        lst(
            [
                'PROMPT_SISTEMA: "analista de conjuntura... use APENAS os dados fornecidos; nunca invente valores, datas ou tendências"',
                "Estrutura pedida: 4 blocos (Atividade, Inflação e juros, Fiscal, Externo e global) + linha de Destaques",
                "temperatura=0.2 mantém o texto sóbrio e próximo dos dados",
                "Import do openai é tardio: só carrega quando o bônus é usado",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    2,
    "A chave nunca é gravada",
    colunas(
        cod(
            [
                'chave = st.text_input("Chave da API (API key)",',
                '                      type="password")',
                "",
                "try:",
                "    texto = gerar_relatorio(todas, base_url=base_url,",
                "                            api_key=chave, modelo=modelo)",
                "    st.markdown(texto)",
                "except Exception as exc:",
                '    st.error(f"Falha ao chamar o modelo: {exc}")',
            ],
            tamanho=15,
        ),
        lst(
            [
                'type="password" esconde a chave na tela',
                "Ela existe só em memória: não vai para arquivo, cache ou log",
                "try/except mostra um erro limpo (sem chave, sem internet) em vez de derrubar o painel",
                "A URL e o modelo ficam num st.expander, com valores padrão em conju/config.py",
            ],
            tamanho=16,
        ),
    ),
)

slide(
    2,
    "Mão na massa",
    lst(
        [
            "Rode o painel e explore a aba Relatório (é preciso uma chave válida para gerar o texto)",
            "Mude a data de referência e veja tabelas e gráficos sendo recortados em tempo real",
            'Clique em "Atualizar dados" e observe o resumo na lateral (st.session_state + _tabelas.clear())',
            "Desafio: sirva o painel na sua rede local (--server.address 0.0.0.0) e acesse de outro aparelho",
            "Para casa: ler PAINEL.md (seções 3 a 6), o passeio guiado pelo app.py",
        ],
        tamanho=19,
    ),
)

slide(
    2,
    "Recapitulando as duas aulas",
    lst(
        [
            "Aula 1: tabelas do projeto (BASE longa e FINAL larga), seleção e filtragem com pandas, gráfico de linha com Plotly",
            "Aula 2: modelo mental do Streamlit (reexecução, cache, session_state), AgGrid, servir local e público com nginx, relatório via LLM",
            "O projeto continua aberto: novas tabelas entram pelo módulo do grupo (baixar + salvar_cache + Tabela) sem tocar no app.py",
            "Onde continuar: github.com/rodrigoesborges/conju-python - README.md (metodologia) e PAINEL.md (guia)",
            "Documentação: docs.streamlit.io - pandas.pydata.org - plotly.com/python",
        ],
        tamanho=19,
    ),
)


CSS = """
* { box-sizing: border-box; margin: 0; padding: 0 }
html, body { height: 100% }
body { background: #17191d; font-family: 'Segoe UI', Calibri, 'Helvetica Neue', sans-serif; overflow: hidden }
#palco { position: fixed; left: 0; right: 0; top: 0; bottom: 54px; display: flex; align-items: center; justify-content: center }
#moldura { width: 1280px; height: 720px; position: relative; transform-origin: center center }
.slide { width: 1280px; height: 720px; background: #fff; position: absolute; inset: 0; display: none; overflow: hidden; box-shadow: 0 12px 44px rgba(0,0,0,.5); border-radius: 6px }
.slide.ativa { display: block }
.slide .corpo { position: absolute; left: 56px; right: 56px; top: 30px; bottom: 34px }
h2.titulo { font-size: 30px; color: #1F4E79; font-weight: 700 }
h2.titulo::after { content: ""; display: block; width: 150px; height: 4px; background: #2E75B6; margin: 10px 0 0; border-radius: 2px }
.conteudo { padding-top: 18px; color: #404040 }
ul.lista { list-style: none }
ul.lista li { margin: 10px 0; line-height: 1.4; padding-left: 26px; position: relative }
ul.lista li::before { content: "\\2022"; color: #2E75B6; position: absolute; left: 6px; font-weight: 700 }
ul.lista li.sub { margin-left: 30px; color: #6a6a6a; font-size: .93em }
ul.lista li.sub::before { content: "\\2013"; color: #9a9a9a }
ul.lista li b { color: #1F4E79 }
pre.codigo { background: #21252B; color: #E6E6E6; font-family: Consolas, 'Cascadia Mono', 'Courier New', monospace; line-height: 1.42; padding: 14px 18px; border-radius: 10px; border: 1px solid #39404A; white-space: pre; overflow: hidden; margin: 10px 0 }
.comentario { color: #8AB48F }
.prompt { color: #C58AE0; font-weight: 700 }
figure.imagem { margin: 8px 0; text-align: center }
figure.imagem img { max-width: 100%; border: 1px solid #C9D3DC; border-radius: 6px }
figure.imagem figcaption { font-size: 13px; color: #8a8a8a; font-style: italic; margin-top: 7px }
.duasfig { display: flex; gap: 26px; justify-content: center }
.duasfig figure.imagem { flex: 1 }
table.tabela { border-collapse: collapse; width: 100%; font-size: 15px; margin: 12px 0 }
table.tabela th { background: #1F4E79; color: #fff; padding: 9px 12px; text-align: left; font-weight: 600 }
table.tabela td { border: 1px solid #D8DEE4; padding: 8px 12px; vertical-align: top; line-height: 1.3 }
table.tabela tr:nth-child(even) td { background: #F6F3EB }
table.tabela td:first-child { color: #1F4E79; font-weight: 600 }
table.tabela td.verde { color: #2F7D32; font-weight: 700 }
.fluxo { display: flex; align-items: stretch; gap: 8px; margin: 20px 0 }
.fluxo .caixa { flex: 1; background: #EAF1F8; border: 1.5px solid #2E75B6; border-radius: 12px; padding: 12px 8px; text-align: center; font-size: 14px; line-height: 1.35; color: #404040 }
.fluxo .caixa b { display: block; margin-bottom: 4px; color: #1F4E79 }
.fluxo .seta { align-self: center; color: #2E75B6; font-size: 26px; font-weight: 700 }
p.nota { text-align: center; color: #808080; font-style: italic; font-size: 14px; margin: 14px 0 0 }
.colunas { display: flex; gap: 34px; margin-top: 6px }
.colunas > div { min-width: 0 }
.rodape { position: absolute; bottom: 10px; left: 56px; font-size: 12px; color: #9a9a9a }
.numslide { position: absolute; bottom: 10px; right: 56px; font-size: 12px; color: #9a9a9a }
.slide.capa { background: #1F4E79; color: #fff }
.slide.capa .cap-conteudo { position: absolute; left: 90px; right: 90px; top: 150px }
.cap-rotulo { color: #9EC5EA; font-weight: 700; letter-spacing: 3px; font-size: 17px; margin-bottom: 22px }
.slide.capa h1 { font-size: 46px; line-height: 1.18; font-weight: 800; margin-bottom: 30px }
.cap-subtitulo { font-size: 20px; color: #D4E4F2; line-height: 1.5 }
.cap-rodape { position: absolute; bottom: 36px; left: 90px; font-size: 14px; color: #A9C1D9 }
#barra { position: fixed; left: 0; right: 0; bottom: 0; height: 54px; background: #14161a; color: #cfd6df; display: flex; align-items: center; justify-content: center; gap: 12px; font-size: 14px; z-index: 10 }
#barra button { background: #2A313B; color: #fff; border: 0; border-radius: 6px; padding: 7px 15px; cursor: pointer; font-size: 14px }
#barra button:hover { background: #3A4450 }
#barra .contador { min-width: 70px; text-align: center; font-variant-numeric: tabular-nums }
#barra .dica { color: #78828e; font-size: 12px; margin-left: 10px }
@media print {
  body { overflow: visible; background: #fff }
  #palco { position: static }
  #moldura { transform: none !important; width: auto; height: auto }
  .slide { display: block !important; position: relative; box-shadow: none; page-break-after: always; margin: 0 auto; border-radius: 0 }
  #barra { display: none }
  @page { size: 1280px 720px; margin: 0 }
}
"""

JS = """
(function () {
  var slides = Array.prototype.slice.call(document.querySelectorAll('.slide'));
  var moldura = document.getElementById('moldura');
  var palco = document.getElementById('palco');
  var contador = document.getElementById('contador');
  var atual = 0;
  var hash = parseInt((location.hash || '#1').replace('#', ''), 10);
  if (hash >= 1 && hash <= slides.length) { atual = hash - 1; }

  function mostrar(i) {
    atual = ((i % slides.length) + slides.length) % slides.length;
    slides.forEach(function (s, k) { s.classList.toggle('ativa', k === atual); });
    contador.textContent = (atual + 1) + ' / ' + slides.length;
    try { history.replaceState(null, '', '#' + (atual + 1)); } catch (e) {}
  }
  function escalar() {
    var s = Math.min(palco.clientWidth / 1280, palco.clientHeight / 720);
    moldura.style.transform = 'scale(' + s + ')';
  }
  window.addEventListener('resize', escalar);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); mostrar(atual + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); mostrar(atual - 1); }
    else if (e.key === 'Home') { mostrar(0); }
    else if (e.key === 'End') { mostrar(slides.length - 1); }
    else if (e.key.toLowerCase() === 'f') { alternarTelaCheia(); }
  });
  document.getElementById('btn-antes').addEventListener('click', function () { mostrar(atual - 1); });
  document.getElementById('btn-depois').addEventListener('click', function () { mostrar(atual + 1); });
  document.querySelectorAll('#barra [data-salto]').forEach(function (b) {
    b.addEventListener('click', function () { mostrar(parseInt(b.getAttribute('data-salto'), 10) - 1); });
  });
  var x0 = null;
  document.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (x0 === null) { return; }
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) { mostrar(atual + (dx < 0 ? 1 : -1)); }
    x0 = null;
  });
  document.addEventListener('dblclick', function () { alternarTelaCheia(); });
  function alternarTelaCheia() {
    if (document.fullscreenElement) { document.exitFullscreen(); }
    else if (document.documentElement.requestFullscreen) { document.documentElement.requestFullscreen(); }
  }
  mostrar(atual);
  escalar();
})();
"""


def montar():
    saltos = []
    vistos = set()
    for i, s in enumerate(SLIDES, 1):
        if s["aula"] not in vistos:
            vistos.add(s["aula"])
            saltos.append((i, s["aula"]))

    partes = []
    for i, s in enumerate(SLIDES, 1):
        if s["capa"]:
            corpo = f'<div class="cap-conteudo">{s["html"]}</div>'
            partes.append(f'<section class="slide capa">{corpo}</section>')
        else:
            rodape = '<div class="rodape">conju-python · Painel de Conjuntura · UnDF</div>'
            numero = f'<div class="numslide">{i}</div>'
            corpo = f'<h2 class="titulo">{esc(s["titulo"])}</h2><div class="conteudo">{s["html"]}</div>'
            partes.append(f'<section class="slide"><div class="corpo">{corpo}</div>{rodape}{numero}</section>')

    botoes = "".join(
        f'<button data-salto="{i}">Aula {a}</button>' for i, a in saltos
    )
    documento = (
        "<!DOCTYPE html>\n"
        '<html lang="pt-BR">\n<head>\n<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>Painel de Conjuntura - Aulas 1 e 2</title>\n"
        f"<style>{CSS}</style>\n</head>\n<body>\n"
        '<div id="palco"><div id="moldura">\n' + "\n".join(partes) + "\n</div></div>\n"
        '<div id="barra">'
        '<button id="btn-antes" title="Anterior (←)">‹</button>'
        '<span class="contador" id="contador"></span>'
        '<button id="btn-depois" title="Próximo (→)">›</button>'
        + botoes
        + '<span class="dica">← → navegar · F / duplo clique = tela cheia · #n link direto</span>'
        "</div>\n"
        f"<script>{JS}</script>\n</body>\n</html>\n"
    )
    SAIDA.write_text(documento, encoding="utf-8")
    print(f"gerado: {SAIDA} ({SAIDA.stat().st_size/1e6:.1f} MB, {len(SLIDES)} slides)")


if __name__ == "__main__":
    montar()
