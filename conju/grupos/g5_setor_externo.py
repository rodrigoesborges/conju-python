# -*- coding: utf-8 -*-
"""Grupo 5 — Setor Externo.

Tarefas (feedback por aluno/tabela):

- **M. (câmbio e reservas)**: o ``grupo_5.ipynb`` entregue estava vazio.
  Implementado do zero com validação empírica: câmbio SGS 1 (R$/US$,
  diária, agregada pela média mensal) e reservas internacionais mensais
  via Ipeadata ``BM12_RES12`` (US$ mi; nov/2026 = 359.797, compatível
  com o estoque ~US$ 360 bi). Os códigos SGS 3696/3697/3698 devolvem
  valores ~5,5 (câmbio, não reservas) e o 3543 é anual — por isso o
  espelho mensal do Ipeadata.
- **S.R. (balança comercial)**: idem, implementada do zero via Ipeadata
  (espelho MDIC/BCB): exportações ``BPAG12_BCX12``, importações
  ``BPAG12_BCM12`` e saldo ``BPAG12_BC12`` (US$ mi mensais), com
  magnitudes conferidas (exportações ~US$ 30-38 bi/mês em 2026).
- **Alanis Borges Silva (conta capital e financeira)**:
  ``conta_capital.py`` trazia o mesmo código repetido três vezes, com
  janela fixa (2015–2026) e download em JSON. Incorporado uma vez só,
  com SGS 22851/22864/22905/22966/22969 (mensal, US$ mi, desde 2015),
  sinais dos itens da conta financeira invertidos (positivo = entrada
  líquida) e agregados Conta Financeira e Conta Capital e Financeira
  recalculados. Reservas e erros e omissões ficam de fora, como no
  original; o Excel/HTML de apresentação não é usado (o dashboard cuida
  da visualização).
- **P. H. L. Garcia (dívida externa, Tabela XII.2)**:
  ``divida_externa.ipynb`` usava SGS 3684/21519/21520/21521/21522/
  24043/3546 desde 2013, trimestralizado pelo último mês do trimestre.
  Conferido: 3684 = 21519 + 21520 = 21521 + 21522 e as reservas SGS
  3546 batem exatamente com o Ipeadata ``BM12_RES12`` já usado aqui
  (por isso a tabela reaproveita o cache de reservas). A "Dívida
  Ampla" do notebook (Bruta + Empréstimos Intercompanhia) soma duas
  vezes o item memo 24043, que já está dentro da dívida bruta — não
  incorporada. Mantida a Dívida Líquida (Bruta − Reservas); valores em
  US$ mi (o notebook mostrava US$ bilhões).
"""
from __future__ import annotations

import pandas as pd

from ..dados import ipeadata, ler_cache, mensalizar, salvar_cache, sgs
from . import Tabela, finalizar

PASTA = "g5_setor_externo"
NOME = "Grupo 5 — Setor Externo"
DESCRICAO = (
    "Câmbio, reservas internacionais, balança comercial, conta capital e financeira "
    "e dívida externa."
)

BALANCA_SERIES = {
    "exportacoes": ("BPAG12_BCX12", "Exportações FOB (US$ mi)"),
    "importacoes": ("BPAG12_BCM12", "Importações FOB (US$ mi)"),
    "saldo": ("BPAG12_BC12", "Saldo da balança comercial (US$ mi)"),
}

CONTA_CAPITAL_SERIES = {
    "Conta Capital": 22851,
    "Investimento Direto": 22864,
    "Investimento em Carteira": 22905,
    "Derivativos": 22966,
    "Outros Investimentos": 22969,
}
ITENS_FINANCEIRA = [
    "Investimento Direto", "Investimento em Carteira", "Derivativos",
    "Outros Investimentos",
]
ORDEM_CONTA_CAPITAL = [
    "Conta Capital e Financeira", "Conta Capital", "Conta Financeira",
    *ITENS_FINANCEIRA,
]
DIVIDA_EXTERNA_SERIES = {
    "Dívida Externa Bruta": 3684,
    "Dívida de Curto Prazo": 21519,
    "Dívida de Médio e Longo Prazo": 21520,
    "Setor Público": 21521,
    "Setor Privado": 21522,
    "Empréstimos Intercompanhia": 24043,
}
ORDEM_DIVIDA = [
    "Dívida Externa Bruta", "Dívida de Curto Prazo",
    "Dívida de Médio e Longo Prazo", "Setor Público", "Setor Privado",
    "Empréstimos Intercompanhia", "Reservas Internacionais", "Dívida Líquida",
]
INICIO_CONTA_CAPITAL = "01/01/2015"
INICIO_DIVIDA_EXTERNA = "01/01/2013"


def _sgs_multiplas(series: dict[str, int], inicio: str) -> pd.DataFrame:
    partes = [sgs(codigo, rotulo, inicio) for rotulo, codigo in series.items()]
    return pd.concat(partes, ignore_index=True)


def baixar():
    baixadas, erros = [], {}

    def _baixar(nome, funcao):
        try:
            resultado = funcao()
            salvar_cache(PASTA, nome, resultado)
            baixadas.append(nome)
        except Exception as exc:
            erros[nome] = str(exc)

    _baixar("cambio", lambda: mensalizar(sgs(1, "Câmbio R$/US$ (média do mês)"), "media"))
    _baixar("reservas", lambda: ipeadata("BM12_RES12", "Reservas internacionais (US$ mi)"))
    for nome, (codigo, rotulo) in BALANCA_SERIES.items():
        _baixar(nome, lambda c=codigo, r=rotulo: ipeadata(c, r))
    _baixar("conta_capital", lambda: _sgs_multiplas(CONTA_CAPITAL_SERIES, INICIO_CONTA_CAPITAL))
    _baixar(
        "divida_externa",
        lambda: _sgs_multiplas(DIVIDA_EXTERNA_SERIES, INICIO_DIVIDA_EXTERNA),
    )
    return baixadas, erros


def _base_conta_capital() -> pd.DataFrame:
    bruto = ler_cache(PASTA, "conta_capital")
    largo = bruto.pivot(index="periodo", columns="indicador", values="valor")
    completo = largo[list(CONTA_CAPITAL_SERIES)].dropna()
    if not completo.empty:
        largo = largo.loc[:completo.index.max()]
    for item in ITENS_FINANCEIRA:
        largo[item] = -largo[item]
    largo["Conta Financeira"] = largo[ITENS_FINANCEIRA].sum(axis=1, min_count=1)
    largo["Conta Capital e Financeira"] = largo["Conta Capital"] + largo["Conta Financeira"]
    return (
        largo.reset_index()
        .melt(id_vars="periodo", var_name="indicador", value_name="valor")
        .dropna(subset=["valor"])
    )


def _base_divida_externa() -> pd.DataFrame:
    bruta = ler_cache(PASTA, "divida_externa")
    reservas = ler_cache(PASTA, "reservas")
    reservas = reservas.assign(periodo=reservas["periodo"].dt.to_period("Q").dt.start_time)
    mensal = (
        reservas.sort_values("periodo")
        .groupby("periodo")["valor"].last()
        .rename("Reservas Internacionais")
    )
    largo = bruta.pivot(index="periodo", columns="indicador", values="valor")
    ultimo = largo["Dívida Externa Bruta"].dropna().index.max()
    largo = largo.loc[:ultimo]
    largo["Reservas Internacionais"] = mensal.reindex(largo.index)
    largo["Dívida Líquida"] = largo["Dívida Externa Bruta"] - largo["Reservas Internacionais"]
    return (
        largo.reset_index()
        .melt(id_vars="periodo", var_name="indicador", value_name="valor")
        .dropna(subset=["valor"])
    )


def _ordenar(df: pd.DataFrame, ordem: list[str]) -> pd.DataFrame:
    df = df.set_index("indicador").reindex(ordem).reset_index()
    return df.dropna(how="all", subset=df.columns[1:])


def tabelas(data_ref: pd.Timestamp | None = None) -> list[Tabela]:
    externo = pd.concat(
        [ler_cache(PASTA, nome) for nome in ("cambio", "reservas")], ignore_index=True
    )
    balanca = pd.concat(
        [ler_cache(PASTA, nome) for nome in BALANCA_SERIES], ignore_index=True
    )
    conta_capital = _base_conta_capital()
    divida_externa = _base_divida_externa()
    return [
        Tabela(
            titulo="Câmbio e reservas internacionais (mensal)",
            df=finalizar(externo, "estoque", "M", data_ref),
            base=externo,
            natureza="estoque", frequencia="M", grafico="linha",
        ),
        Tabela(
            titulo="Balança comercial mensal (US$ mi, FOB)",
            df=finalizar(balanca, "fluxo", "M", data_ref),
            base=balanca,
            natureza="fluxo", frequencia="M", grafico="linha",
        ),
        Tabela(
            titulo="Conta capital e financeira (BCB, US$ mi, mensal)",
            df=_ordenar(finalizar(conta_capital, "fluxo", "M", data_ref), ORDEM_CONTA_CAPITAL),
            base=conta_capital,
            natureza="fluxo", frequencia="M", grafico="linha",
            observacoes=[
                "SGS 22851, 22864, 22905, 22966 e 22969 (BPM6), US$ milhões. "
                "Sinais dos itens da conta financeira invertidos: positivo = "
                "entrada líquida.",
                "Conta Financeira = Investimento Direto + Investimento em "
                "Carteira + Derivativos + Outros Investimentos; Conta Capital "
                "e Financeira = Conta Capital + Conta Financeira.",
                "Reservas internacionais, erros e omissões e o recorte "
                "específico do script ficam de fora; meses incompletos no fim "
                "são descartados.",
            ],
        ),
        Tabela(
            titulo="Dívida externa bruta, líquida e reservas (BCB, US$ mi, trimestral)",
            df=_ordenar(finalizar(divida_externa, "estoque", "Q", data_ref), ORDEM_DIVIDA),
            base=divida_externa,
            natureza="estoque", frequencia="Q", grafico="linha",
            observacoes=[
                "SGS 3684, 21519, 21520, 21521, 21522 e 24043 (Tabela XII.2), "
                "US$ milhões; trimestre fechado pelo último mês. Para "
                "estoques, as colunas de acumulado repetem o nível.",
                "Dívida Líquida = Dívida Externa Bruta − Reservas "
                "Internacionais (espelho Ipeadata, idêntico ao SGS 3546).",
                "Empréstimos Intercompanhia é item memo já incluído na "
                "Dívida Externa Bruta: a 'Dívida Ampla' do notebook "
                "(Bruta + Intercompanhia) duplicaria o valor e não é "
                "reproduzida. O notebook exibia US$ bilhões (÷ 1.000).",
            ],
        ),
    ]
