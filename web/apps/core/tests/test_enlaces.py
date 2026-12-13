"""Política única de enlaces (LNK-01): externos en pestaña nueva, internos en la misma."""

from html.parser import HTMLParser
from unittest import mock

from django.test import TestCase, override_settings

from apps.contacto.views import SESION_ENVIADO
from apps.core.links import es_url_externa
from apps.core.tests.test_qa_rutas_y_consistencia import RUTAS_HTML_PUBLICAS
from apps.products.catalog import pages

RELEASE_FALSO = [
    {
        "tag": "v0.1.0",
        "date": "2026-12-01",
        "url": "https://github.com/Blandskron/KronCode/releases/tag/v0.1.0",
        "assets": [
            ["kroncode.msi", "https://github.com/Blandskron/KronCode/releases/download/v0.1.0/kroncode.msi"]
        ],
    }
]


class _Enlaces(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.enlaces: list[dict[str, str]] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            datos = {k: v or "" for k, v in attrs}
            if "href" in datos:
                self.enlaces.append(datos)


@override_settings(BLANDSKRON_WHATSAPP="+56912345678")
class PoliticaEnlacesTests(TestCase):
    def _verificar(self, ruta: str, html: str) -> None:
        parser = _Enlaces()
        parser.feed(html)
        self.assertTrue(parser.enlaces, f"Sin enlaces en {ruta}")
        for enlace in parser.enlaces:
            href = enlace["href"]
            if es_url_externa(href):
                self.assertEqual(enlace.get("target"), "_blank", f"{ruta}: externo sin target {href}")
                rel = enlace.get("rel", "").split()
                self.assertIn("noopener", rel, f"{ruta}: externo sin noopener {href}")
                self.assertIn("noreferrer", rel, f"{ruta}: externo sin noreferrer {href}")
            else:
                self.assertNotIn("target", enlace, f"{ruta}: interno con target {href}")

    def _get(self, ruta: str) -> str:
        respuesta = self.client.get(ruta, secure=True)
        self.assertEqual(respuesta.status_code, 200, ruta)
        return respuesta.content.decode("utf-8")

    def test_rutas_del_sitio_general(self) -> None:
        for ruta in RUTAS_HTML_PUBLICAS:
            with self.subTest(ruta=ruta):
                self._verificar(ruta, self._get(ruta))

    def test_pagina_de_gracias(self) -> None:
        sesion = self.client.session
        sesion[SESION_ENVIADO] = True
        sesion.save()
        self._verificar("/contacto/gracias/", self._get("/contacto/gracias/"))

    @mock.patch("apps.products.views.load_releases", return_value=RELEASE_FALSO)
    def test_rutas_de_productos(self, _releases) -> None:
        for ruta, _ in pages():
            with self.subTest(ruta=ruta):
                self._verificar("/" + ruta, self._get("/" + ruta))
