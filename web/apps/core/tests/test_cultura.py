"""Pruebas de /cultura/: contenido, enlaces, integración y reglas de contenido verificable."""

import json
import re

from django.test import TestCase
from django.urls import reverse

from apps.core import cultura


class CulturaTests(TestCase):
    def setUp(self) -> None:
        self.resp = self.client.get(reverse("core:cultura"))
        self.html = self.resp.content.decode("utf-8")

    def test_responde_200_con_seo_basico(self) -> None:
        self.assertEqual(self.resp.status_code, 200)
        self.assertIn("<title>Cultura de ingeniería y trabajo híbrido | BLANDSKRON SpA</title>", self.html)
        self.assertIn('rel="canonical" href="https://blandskron.cl/cultura/"', self.html)
        self.assertIn('property="og:url" content="https://blandskron.cl/cultura/"', self.html)
        self.assertEqual(self.html.count("<h1"), 1)

    def test_secciones_e_indice_coinciden(self) -> None:
        for ancla, _ in cultura.INDICE:
            self.assertIn(f'id="{ancla}"', self.html)
            self.assertIn(f'href="#{ancla}"', self.html)

    def test_contenido_completo(self) -> None:
        self.assertEqual(len(cultura.VALORES), 11)
        for grupo in (cultura.VALORES, cultura.MODELO_LABORAL, cultura.IA_EN_LA_CULTURA, cultura.PERFILES):
            for v in grupo:
                self.assertIn(v.titulo, self.html)
        for d in cultura.DECLARACIONES:
            self.assertIn(d.titulo, self.html)
        self.assertIn("Forward Deployed Engineering", self.html)

    def test_distingue_presente_y_futuro(self) -> None:
        self.assertIn(cultura.DESARROLLO_HOY.etiqueta, self.html)
        self.assertIn(cultura.DESARROLLO_FUTURO.etiqueta, self.html)

    def test_no_promete_condiciones_ni_vacantes(self) -> None:
        visible = re.sub(r"<script.*?</script>", " ", self.html, flags=re.S)
        texto = re.sub(r"<[^>]+>", " ", visible).lower()
        self.assertIn("se acuerdan por escrito", texto)
        self.assertIn("no tenemos procesos de selección abiertos", texto)
        for prohibido in ("garantizad", "certificad iso", "vacante", "[", "pendiente"):
            self.assertNotIn(prohibido, texto)

    def test_enlaces_del_ecosistema_y_ctas(self) -> None:
        for e in cultura.ENLACES_ECOSISTEMA:
            self.assertIn(f'href="{e.url}"', self.html)
        for interno in ("/servicios/", "/tecnologia-propia/", "/empresa/", "/contacto/"):
            self.assertIn(f'href="{interno}"', self.html)
        self.assertIn('href="https://github.com/Blandskron"', self.html)
        self.assertIn("mailto:", self.html)

    def test_breadcrumb_json_ld(self) -> None:
        bloque = re.search(r'<script type="application/ld\+json">(.*?)</script>', self.html, re.S)
        assert bloque is not None
        datos = json.loads(bloque.group(1))
        migas = next(n for n in datos["@graph"] if n["@type"] == "BreadcrumbList")
        self.assertEqual(migas["itemListElement"][-1]["name"], "Cultura")

    def test_integrada_en_header_footer_sitemap_y_llms(self) -> None:
        self.assertIn('href="/cultura/" aria-current="page"', self.html)
        portada = self.client.get("/").content.decode("utf-8")
        self.assertIn('href="/cultura/"', portada)
        self.assertIn("Cultura y trabajo", portada)
        self.assertIn("/cultura/", self.client.get("/sitemap.xml").content.decode("utf-8"))
        self.assertIn("/cultura/", self.client.get("/llms.txt").content.decode("utf-8"))
