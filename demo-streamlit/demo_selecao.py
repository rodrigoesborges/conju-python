# -*- coding: utf-8 -*-
"""Seleção e filtragem das tabelas do projeto + gráfico de linha."""
import pandas as pd
import streamlit as st

from conju.grupos import tabelas_de_todos
from conju.viz import grafico_linha

st.title("Tabelas dos grupos — seleção e filtragem")

todas = tabelas_de_todos()

grupo = st.selectbox("Grupo", list(todas))
tabelas = todas[grupo]
titulo = st.selectbox("Tabela", [t.titulo for t in tabelas])
tabela = next(t for t in tabelas if t.titulo == titulo)
inicio = st.date_input("Gráfico a partir de", value=pd.Timestamp("2020-01-01"))

st.dataframe(tabela.df, width="stretch", hide_index=True)

if tabela.base is not None:
    base = tabela.base[tabela.base["periodo"] >= pd.Timestamp(inicio)]
    st.plotly_chart(grafico_linha(base, tabela.titulo), width="stretch")
