"""Pruebas de SEO, JSON-LD, sitemap, archivos técnicos y redirecciones 301 (BSK-060, BSK-061)."""

import json
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

from django.conf import settings
from django.test import TestCase, override_settings
from django.urls import reverse

from apps.casos.models import Caso
from apps.servicios.content import SERVICIOS

JSON_LD_RE = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>',
    re.DOTALL,
)


def _extraer_json_ld(html: str) -> list[dict[str, object]]:
    bloques = JSON_LD_RE.findall(html)
    return [json.loads(b) for b in bloques]


class SeoYArchivosTecnicosTests(TestCase):
    def test_portada_emite_json_ld_valido_con_organization_website_y_8_services(self) -> None:
        resp = self.client.get(reverse("core:inicio"))
        self.assertEqual(resp.status_code, 200)
        bloques = _extraer_json_ld(resp.content.decode("utf-8"))
        self.assertEqual(len(bloques), 1)
        grafo = bloques[0]["@graph"]
        assert isinstance(grafo, list)
        tipos = [nodo["@type"] for nodo in grafo]
        self.assertIn("Organization", tipos)
        self.assertIn("WebSite", tipos)
        self.assertEqual(tipos.count("Service"), 8)

    def test_detalle_solucion_emite_service_faqpage_y_breadcrumbs(self) -> None:
        servicio = SERVICIOS[0]
        resp = self.client.get(reverse("servicios:detalle", args=[servicio.slug]))
        self.assertEqual(resp.status_code, 200)
        bloques = _extraer_json_ld(resp.content.decode("utf-8"))
        self.assertEqual(len(bloques), 1)
        grafo = bloques[0]["@graph"]
        assert isinstance(grafo, list)
        tipos = {nodo["@type"] for nodo in grafo}
        self.assertEqual(tipos, {"Organization", "BreadcrumbList", "Service", "FAQPage"})

    def test_sitemap_xml_incluye_8_soluciones_y_excluye_gracias_y_cota(self) -> None:
        resp = self.client.get(reverse("core:sitemap"))
        self.assertEqual(resp.status_code, 200)
        self.assertIn("application/xml", resp["Content-Type"])
        root = ET.fromstring(resp.content)
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [el.text or "" for el in root.findall("sm:url/sm:loc", ns)]

        for s in SERVICIOS:
            self.assertIn(f"{settings.SITE_URL}{s.url}", locs)
        self.assertIn(f"{settings.SITE_URL}/tecnologia-propia/", locs)
        self.assertIn(f"{settings.SITE_URL}/empresa/", locs)
        self.assertIn(f"{settings.SITE_URL}/contacto/", locs)
        self.assertFalse(any("/contacto/gracias/" in loc for loc in locs))
        self.assertFalse(any("/_cota/" in loc for loc in locs))
        self.assertFalse(any("/casos/" in loc for loc in locs))

    def test_sitemap_xml_incluye_casos_cuando_hay_dos_o_mas_publicados(self) -> None:
        for idx in (1, 2):
            Caso.objects.create(
                titulo=f"Caso {idx}",
                slug=f"caso-seo-{idx}",
                cliente="Empresa chilena",
                sector="Servicios",
                anio=2026,
                servicio="rag-y-conocimiento-corporativo",
                desafio="Desafío de prueba",
                solucion="Solución de prueba",
                autorizado_por_cliente=True,
                publicado=True,
            )
        resp = self.client.get(reverse("core:sitemap"))
        xml_texto = resp.content.decode("utf-8")
        self.assertIn("/casos/", xml_texto)
        self.assertIn("/casos/caso-seo-1/", xml_texto)
        self.assertIn("/casos/caso-seo-2/", xml_texto)

    def test_robots_txt_y_modo_noindex(self) -> None:
        resp = self.client.get(reverse("core:robots"))
        self.assertEqual(resp.status_code, 200)
        texto = resp.content.decode("utf-8")
        self.assertIn("Sitemap:", texto)
        self.assertNotIn(settings.DJANGO_ADMIN_PATH, texto)
        self.assertIn("Disallow: /contacto/gracias/", texto)

        admin_resp = self.client.get(reverse("admin:login"))
        self.assertEqual(admin_resp.get("X-Robots-Tag"), "noindex, nofollow")
        inicio_resp = self.client.get(reverse("core:inicio"))
        self.assertIsNone(inicio_resp.get("X-Robots-Tag"))

        with override_settings(SITE_NOINDEX=True):
            resp_ni = self.client.get(reverse("core:robots"))
            self.assertEqual(resp_ni.content.decode("utf-8"), "User-agent: *\nDisallow: /\n")

    def test_llms_humans_y_security_txt(self) -> None:
        llms = self.client.get(reverse("core:llms"))
        self.assertEqual(llms.status_code, 200)
        self.assertIn("BLANDSKRON SpA", llms.content.decode("utf-8"))
        self.assertIn("Agnara", llms.content.decode("utf-8"))

        humans = self.client.get(reverse("core:humans"))
        self.assertEqual(humans.status_code, 200)
        self.assertIn("Santiago, Chile", humans.content.decode("utf-8"))

        sec = self.client.get(reverse("core:security_txt"))
        self.assertEqual(sec.status_code, 200)
        sec_txt = sec.content.decode("utf-8")
        self.assertIn(f"Contact: mailto:{settings.CONTACT_EMAIL_PUBLIC}", sec_txt)
        self.assertIn("Expires:", sec_txt)

    def test_imagen_social_og_existe_y_mide_1200x630(self) -> None:
        ruta = Path(settings.BASE_DIR) / "static" / "brand" / "social.png"
        self.assertTrue(ruta.is_file())
        cabecera = ruta.read_bytes()[:24]
        sig, _, ancho, alto = struct.unpack(">8s8sII", cabecera)
        self.assertEqual(sig[:4], b"\x89PNG")
        self.assertEqual((ancho, alto), (1200, 630))

        portada = self.client.get(reverse("core:inicio")).content.decode("utf-8")
        self.assertIn("brand/social.png", portada)
        self.assertIn('property="og:image:width" content="1200"', portada)


class RedireccionesCompatibilidadTests(TestCase):
    def test_redirecciones_301_rutas_html_legadas(self) -> None:
        casos = (
            ("/index.html", "/"),
            ("/privacidad/index.html", "/privacidad/"),
            ("/terminos/index.html", "/terminos/"),
        )
        for origen, destino in casos:
            resp = self.client.get(origen)
            self.assertEqual(resp.status_code, 301, f"{origen} debe devolver 301")
            self.assertEqual(resp["Location"], destino)

    @override_settings(
        ALLOWED_HOSTS=["www.blandskron.cl", "blandskron.cl"],
        SITE_URL="https://blandskron.cl",
    )
    def test_middleware_redirige_www_a_host_canonico_301(self) -> None:
        resp = self.client.get(
            "/servicios/?origen=test",
            HTTP_HOST="www.blandskron.cl",
        )
        self.assertEqual(resp.status_code, 301)
        self.assertEqual(resp["Location"], "https://blandskron.cl/servicios/?origen=test")
