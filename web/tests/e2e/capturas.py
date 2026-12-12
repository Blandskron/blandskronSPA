"""Ejecutar explícitamente con pytest tests/e2e/capturas.py."""

import json
import os
from pathlib import Path

import pytest

from apps.servicios.content import SERVICIOS

RUTAS = [
    "/",
    "/empresa/",
    "/privacidad/",
    "/terminos/",
    "/accesibilidad/",
    "/contacto/",
    "/contacto/gracias/",
    "/servicios/",
    "/tecnologia-propia/",
    "/_cota/",
    "/inexistente/",
    "/casos/",
    *(f"/servicios/{s.slug}/" for s in SERVICIOS),
]


@pytest.mark.django_db(transaction=True)
def test_capturas(settings, live_server, page):
    salida = Path("../test-results") / os.environ["CAPTURAS"]
    salida.mkdir(parents=True, exist_ok=True)
    page.emulate_media(reduced_motion="reduce")
    for tema in ("light", "dark"):
        page.add_init_script(f"localStorage.setItem('bsk-cl-theme', '{tema}')")
        for ancho in (390, 768, 1440):
            page.set_viewport_size({"width": ancho, "height": 850})
            for ruta in RUTAS:
                settings.DEBUG = ruta == "/_cota/"
                archivo = salida / f"{ruta.strip('/').replace('/', '-') or 'inicio'}-{tema}-{ancho}"
                respuesta = page.goto(live_server.url + ruta)
                assert respuesta.status == (404 if ruta in ("/inexistente/", "/casos/") else 200)
                page.evaluate("document.fonts.ready")
                page.screenshot(path=archivo.with_suffix(".png"), full_page=True, animations="disabled")
                datos = page.evaluate("""() => ({
                    tema: document.documentElement.dataset.theme,
                    texto: document.body.innerText,
                    exceso: document.documentElement.scrollWidth - innerWidth,
                    nodos: Array.from(document.body.querySelectorAll('*'), e => {
                        const s = getComputedStyle(e), r = e.getBoundingClientRect()
                        return [e.tagName, e.id, r.x, r.y, r.width, r.height, s.color,
                                s.background, s.font, s.padding, s.margin, s.border, s.borderRadius]
                    })
                })""")
                archivo.with_suffix(".json").write_text(json.dumps(datos), encoding="utf8")
                assert datos["exceso"] <= 0 and datos["tema"] == tema, archivo
