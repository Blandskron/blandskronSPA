"""Suite E2E y accesibilidad axe-core en 5 anchos × 2 temas (BSK-071)."""

import pytest
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect

from apps.contacto.models import Lead
from tests.e2e.conftest import assert_sin_desborde_horizontal, assert_sin_violaciones_graves

ANCHOS = (320, 390, 768, 1024, 1440)
TEMAS = ("light", "dark")


def _aplicar_tema(page: Page, tema: str) -> None:
    page.evaluate(
        "(t) => { localStorage.setItem('bsk-cl-theme', t); "
        "document.documentElement.setAttribute('data-theme', t); }",
        tema,
    )
    page.reload(wait_until="networkidle")
    assert page.locator("html").get_attribute("data-theme") == tema


@pytest.mark.django_db(transaction=True)
@pytest.mark.parametrize("tema", TEMAS)
@pytest.mark.parametrize("ancho", ANCHOS)
def test_portada_cinco_anchos_dos_temas_sin_desborde_ni_axe(
    live_server, page: Page, axe: Axe, ancho: int, tema: str
) -> None:
    errores_consola: list[str] = []
    page.on("pageerror", lambda err: errores_consola.append(str(err)))

    page.set_viewport_size({"width": ancho, "height": 800})
    page.goto(f"{live_server.url}/", wait_until="networkidle")
    _aplicar_tema(page, tema)

    contexto = f"/ ({ancho}px, {tema})"
    assert_sin_desborde_horizontal(page, contexto)
    assert_sin_violaciones_graves(axe, page, contexto)
    assert errores_consola == [], f"Errores JS en {contexto}: {errores_consola}"


@pytest.mark.django_db(transaction=True)
@pytest.mark.parametrize(
    "ruta",
    (
        "/servicios/ia-generativa-y-agentes/",
        "/contacto/",
        "/privacidad/",
        "/ruta-inexistente-e2e-404/",
    ),
)
@pytest.mark.parametrize("ancho", (320, 1440))
def test_paginas_clave_y_404_accesibles_sin_desborde(
    live_server, page: Page, axe: Axe, ruta: str, ancho: int
) -> None:
    page.set_viewport_size({"width": ancho, "height": 800})
    resp = page.goto(f"{live_server.url}{ruta}", wait_until="networkidle")
    assert resp is not None
    if "404" in ruta:
        assert resp.status == 404
    else:
        assert resp.status == 200

    for tema in TEMAS:
        _aplicar_tema(page, tema)
        contexto = f"{ruta} ({ancho}px, {tema})"
        assert_sin_desborde_horizontal(page, contexto)
        assert_sin_violaciones_graves(axe, page, contexto)


@pytest.mark.django_db(transaction=True)
def test_interacciones_portada_tabs_menu_movil_y_tema(live_server, page: Page) -> None:
    # 1. Escritorio: cambio de tema persistente y pestañas ARIA con clic y teclado
    page.set_viewport_size({"width": 1440, "height": 900})
    page.goto(f"{live_server.url}/", wait_until="networkidle")

    tema_inicial = page.locator("html").get_attribute("data-theme") or "light"
    esperado = "dark" if tema_inicial == "light" else "light"
    page.locator("#theme-btn").click()
    assert page.locator("html").get_attribute("data-theme") == esperado
    page.reload(wait_until="networkidle")
    assert page.locator("html").get_attribute("data-theme") == esperado

    tabs = page.locator('#industrias [role="tab"]')
    expect(tabs).to_have_count(6)
    tabs.nth(1).click()
    expect(tabs.nth(1)).to_have_attribute("aria-selected", "true")
    expect(page.locator("#panel-financieros")).to_be_visible()
    expect(page.locator("#panel-retail")).to_be_hidden()

    tabs.nth(1).press("ArrowDown")
    expect(tabs.nth(2)).to_have_attribute("aria-selected", "true")
    tabs.nth(2).press("End")
    expect(tabs.nth(5)).to_have_attribute("aria-selected", "true")
    tabs.nth(5).press("Home")
    expect(tabs.nth(0)).to_have_attribute("aria-selected", "true")

    # 2. Móvil: menú se abre, Escape cierra y devuelve foco al botón
    page.set_viewport_size({"width": 390, "height": 800})
    menu_btn = page.locator(".menu-btn")
    mobile_nav = page.locator("#mobile-nav")
    menu_btn.click()
    expect(menu_btn).to_have_attribute("aria-expanded", "true")
    expect(mobile_nav).to_be_visible()

    page.keyboard.press("Escape")
    expect(menu_btn).to_have_attribute("aria-expanded", "false")
    expect(menu_btn).to_be_focused()


@pytest.mark.django_db(transaction=True)
def test_flujo_formulario_contacto_invalido_y_valido(live_server, page: Page) -> None:
    page.set_viewport_size({"width": 1280, "height": 900})
    page.goto(f"{live_server.url}/contacto/", wait_until="networkidle")

    # Envío vacío muestra resumen accesible
    page.locator('form[data-contact-form] button[type="submit"]').click()
    page.wait_for_load_state("networkidle")
    expect(page.locator("#form-error-summary")).to_be_visible()
    expect(page.locator("#id_nombre")).to_have_attribute("aria-invalid", "true")

    # Espera >= 3 s para superar la protección anti-spam temporal y envía válido
    page.wait_for_timeout(3200)
    page.fill("#id_nombre", "Camila Rojas")
    page.fill("#id_correo", "camila.rojas@empresa.cl")
    page.fill("#id_empresa", "Empresa Demo SpA")
    page.fill("#id_mensaje", "Necesitamos implementar un asistente RAG sobre procedimientos internos.")
    page.check("#id_consentimiento")
    page.locator('form[data-contact-form] button[type="submit"]').click()

    page.wait_for_url("**/contacto/gracias/")
    expect(page.locator("h1")).to_contain_text("Recibimos tu solicitud.")
    assert Lead.objects.filter(correo="camila.rojas@empresa.cl").count() == 1


@pytest.mark.django_db(transaction=True)
def test_contrato_corporativo(live_server, page: Page) -> None:
    page.goto(live_server.url)
    expect(page.locator(".footer h2")).to_have_count(5)
    page.keyboard.press("Tab")
    expect(page.locator(".skip")).to_be_focused()
    for tema in TEMAS:
        _aplicar_tema(page, tema)
        boton = page.locator(".hero .btn").first
        expect(boton).to_have_css("border-radius", "8px")
        expect(boton).to_have_css("min-height", "52px")
        for marca in page.locator(".sep-mark").all():
            expect(marca).to_have_attribute("aria-hidden", "true")
            expect(marca).to_have_css("width", "17px")
            expect(marca).to_have_css("height", "31px")
        expect(page.locator(".sep-mark").first).to_be_attached()
