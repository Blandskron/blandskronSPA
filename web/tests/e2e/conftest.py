"""Configuración de pruebas E2E con Playwright y axe-core (BSK-071)."""

import os

import pytest
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page

os.environ.setdefault("DJANGO_ALLOW_ASYNC_UNSAFE", "true")

IMPACTS_BLOQUEANTES = {"serious", "critical"}


@pytest.fixture(scope="session")
def axe() -> Axe:
    return Axe()


def assert_sin_violaciones_graves(axe: Axe, page: Page, contexto: str) -> None:
    resultado = axe.run(page)
    violaciones = resultado.response.get("violations", [])
    graves = [v for v in violaciones if v.get("impact") in IMPACTS_BLOQUEANTES]
    if graves:
        detalle = "; ".join(
            f"{v['id']} ({v['impact']}): {v.get('help', '')} [{len(v.get('nodes', []))} nodos]"
            for v in graves
        )
        pytest.fail(f"Violaciones axe graves en {contexto}: {detalle}")


def assert_sin_desborde_horizontal(page: Page, contexto: str) -> None:
    medidas = page.evaluate(
        "() => ({ scrollWidth: document.documentElement.scrollWidth, "
        "clientWidth: document.documentElement.clientWidth })"
    )
    assert medidas["scrollWidth"] <= medidas["clientWidth"], (
        f"Desborde horizontal en {contexto}: "
        f"scrollWidth={medidas['scrollWidth']} > clientWidth={medidas['clientWidth']}"
    )
