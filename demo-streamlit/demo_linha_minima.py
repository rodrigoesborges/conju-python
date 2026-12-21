# -*- coding: utf-8 -*-
"""Painel mínimo: ler um CSV do cache, filtrar o período e desenhar a linha."""
import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Selic — meta (% a.a.)")

base = pd.read_csv("cache/g4_politica_monetaria/selic_meta.csv", parse_dates=["periodo"])
base = base[base["periodo"] >= "2020-01-01"]

st.plotly_chart(px.line(base, x="periodo", y="valor", title="Taxa Selic meta"))
