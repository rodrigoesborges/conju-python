# -*- coding: utf-8 -*-
"""Captura telas do painel (8501) e dos demos (8502/8503) com Playwright."""
from pathlib import Path

from playwright.sync_api import sync_playwright

SAIDA = Path(__file__).resolve().parent / "capturas"
SAIDA.mkdir(exist_ok=True)


def esperar_render(pagina, extra_ms=7000):
    pagina.wait_for_selector('[data-testid="stPlotlyChart"]', timeout=120000)
    pagina.wait_for_timeout(extra_ms)


def clicar_aba(pagina, nome):
    for seletor in (
        lambda: pagina.get_by_role("tab", name=nome),
        lambda: pagina.locator('button[data-baseweb="tab"]', has_text=nome),
    ):
        try:
            seletor().first.click(timeout=15000)
            pagina.wait_for_timeout(6000)
            return True
        except Exception:
            continue
    return False


def grafico_visivel(pagina, indice):
    return pagina.locator('[data-testid="stPlotlyChart"] >> visible=true').nth(indice)


with sync_playwright() as p:
    navegador = p.chromium.launch()
    pagina = navegador.new_page(
        viewport={"width": 1440, "height": 900}, device_scale_factor=2
    )

    # --- painel principal (porta 8501) -------------------------------------
    pagina.goto("http://localhost:8501", wait_until="networkidle")
    esperar_render(pagina, 9000)
    pagina.screenshot(path=str(SAIDA / "01_painel_atividade.png"))

    grafico_visivel(pagina, 0).scroll_into_view_if_needed()
    pagina.wait_for_timeout(2500)
    pagina.screenshot(path=str(SAIDA / "02_grafico_atividade.png"))

    if clicar_aba(pagina, "Monetária"):
        pagina.screenshot(path=str(SAIDA / "03_tabela_juros.png"))
        for indice, nome in [(0, "04_grafico_selic"), (2, "05_grafico_barras"), (3, "06_grafico_pizza")]:
            try:
                grafico_visivel(pagina, indice).scroll_into_view_if_needed()
                pagina.wait_for_timeout(2500)
                pagina.screenshot(path=str(SAIDA / f"{nome}.png"))
            except Exception as exc:
                print(f"falha {nome}: {exc}")

    try:
        pagina.locator('[data-testid="stSidebar"]').screenshot(
            path=str(SAIDA / "07_sidebar.png")
        )
    except Exception as exc:
        print(f"falha sidebar: {exc}")

    if clicar_aba(pagina, "Relatório"):
        try:
            pagina.get_by_text("Configuração do modelo").first.click(timeout=15000)
            pagina.wait_for_timeout(2000)
        except Exception as exc:
            print(f"falha expander: {exc}")
        pagina.screenshot(path=str(SAIDA / "08_relatorio.png"))

    # --- demo mínimo (porta 8502) ------------------------------------------
    pagina.goto("http://localhost:8502", wait_until="networkidle")
    esperar_render(pagina, 4000)
    pagina.screenshot(path=str(SAIDA / "09_demo_minima.png"))

    # --- demo de seleção (porta 8503) ---------------------------------------
    pagina.goto("http://localhost:8503", wait_until="networkidle")
    esperar_render(pagina, 6000)
    pagina.screenshot(path=str(SAIDA / "10_demo_selecao.png"))
    try:
        grafico_visivel(pagina, 0).scroll_into_view_if_needed()
        pagina.wait_for_timeout(2500)
        pagina.screenshot(path=str(SAIDA / "11_demo_selecao_grafico.png"))
    except Exception as exc:
        print(f"falha demo grafico: {exc}")

    navegador.close()

print("capturas concluídas em", SAIDA)
