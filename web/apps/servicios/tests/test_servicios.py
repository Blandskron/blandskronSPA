"""Pruebas de contenido estructurado, soluciones y tecnología propia (BSK-040, BSK-045)."""

import re
from dataclasses import fields, is_dataclass

from django.conf import settings
from django.templatetags.static import static
from django.test import SimpleTestCase
from django.urls import reverse

from apps.servicios.content import (
    CERTIFICACIONES,
    CICLO_VIDA_IA,
    FRASES_ROTATIVAS,
    HERO_METRICAS,
    INDUSTRIAS,
    INSIGHTS,
    MODELOS_SERVICIO,
    PILARES_IA,
    PIPELINE_PASOS,
    PLATAFORMAS_PORTADA,
    PLATAFORMAS_PROPIAS,
    SERVICIOS,
    SERVICIOS_POR_SLUG,
    TECNOLOGIAS_MARQUEE,
    VALORES_TALENTO,
)

SLUGS_DEFINITIVOS = (
    "ia-generativa-y-agentes",
    "rag-y-conocimiento-corporativo",
    "automatizacion-inteligente",
    "ingenieria-de-software",
    "datos-y-analitica",
    "ciberseguridad-y-gobierno-de-ia",
    "cloud-y-devops",
    "consultoria-y-formacion",
)

MARCADORES_PROHIBIDOS = re.compile(r"\[[^\]]{3,}\]|\bPENDIENTE\b|\bPOR CONFIRMAR\b", re.IGNORECASE)


def _extraer_textos(obj: object) -> list[str]:
    if isinstance(obj, str):
        return [obj]
    if is_dataclass(obj):
        textos: list[str] = []
        for f in fields(obj):
            textos.extend(_extraer_textos(getattr(obj, f.name)))
        return textos
    if isinstance(obj, (tuple, list)):
        textos = []
        for item in obj:
            textos.extend(_extraer_textos(item))
        return textos
    return []


class ContenidoEstructuradoTests(SimpleTestCase):
    def test_ocho_soluciones_con_slugs_definitivos(self) -> None:
        self.assertEqual(len(SERVICIOS), 8)
        self.assertEqual(tuple(s.slug for s in SERVICIOS), SLUGS_DEFINITIVOS)
        self.assertEqual(set(SERVICIOS_POR_SLUG.keys()), set(SLUGS_DEFINITIVOS))

    def test_estructuras_principales_completas(self) -> None:
        self.assertEqual(len(FRASES_ROTATIVAS), 4)
        self.assertEqual(len(PIPELINE_PASOS), 5)
        self.assertEqual(len(HERO_METRICAS), 4)
        self.assertEqual(len(PILARES_IA), 3)
        self.assertEqual(len(CICLO_VIDA_IA), 5)
        self.assertEqual(len(INDUSTRIAS), 6)
        for ind in INDUSTRIAS:
            self.assertEqual(len(ind.usos), 4, f"{ind.nombre} debe tener 4 casos de uso")
        self.assertEqual(len(MODELOS_SERVICIO), 4)
        self.assertEqual(len(PLATAFORMAS_PORTADA), 5)
        self.assertEqual(len(PLATAFORMAS_PROPIAS), 7)
        self.assertEqual(len(CERTIFICACIONES), 8)
        self.assertEqual(len(TECNOLOGIAS_MARQUEE), 12)
        self.assertEqual(len(INSIGHTS), 3)
        self.assertEqual(len(VALORES_TALENTO), 4)

    def test_cero_marcadores_pendientes_en_contenido(self) -> None:
        colecciones = (
            FRASES_ROTATIVAS,
            PIPELINE_PASOS,
            HERO_METRICAS,
            PILARES_IA,
            CICLO_VIDA_IA,
            SERVICIOS,
            INDUSTRIAS,
            MODELOS_SERVICIO,
            PLATAFORMAS_PROPIAS,
            CERTIFICACIONES,
            TECNOLOGIAS_MARQUEE,
            INSIGHTS,
            VALORES_TALENTO,
        )
        for col in colecciones:
            for texto in _extraer_textos(col):
                self.assertIsNone(
                    MARCADORES_PROHIBIDOS.search(texto),
                    f"Marcador prohibido en content.py: {texto!r}",
                )


class GuiasDescargablesTests(SimpleTestCase):
    databases = {"default"}

    def test_cada_insight_ofrece_un_pdf_existente_desde_la_portada(self) -> None:
        html = self.client.get(reverse("core:inicio")).content.decode("utf-8")
        for guia in INSIGHTS:
            with self.subTest(guia=guia.archivo):
                pdf = settings.BASE_DIR / "static" / guia.ruta_estatica
                self.assertTrue(pdf.read_bytes().startswith(b"%PDF-"))
                self.assertTrue((settings.BASE_DIR / "guias" / guia.archivo).with_suffix(".html").is_file())
                self.assertIn(f'href="{static(guia.ruta_estatica)}" download="{guia.archivo}"', html)
        self.assertEqual(html.count("Descargar guía gratuita"), len(INSIGHTS))


class ServiciosVistasTests(SimpleTestCase):
    databases = {"default"}

    def test_indice_servicios_lista_ocho_soluciones(self) -> None:
        resp = self.client.get(reverse("servicios:indice"))
        self.assertEqual(resp.status_code, 200)
        html = resp.content.decode("utf-8")
        for s in SERVICIOS:
            self.assertIn(s.nombre, html)
            self.assertIn(f'href="{s.url}"', html)

    def test_detalle_ocho_soluciones_titulos_y_descripciones_unicos(self) -> None:
        titulos: set[str] = set()
        descripciones: set[str] = set()
        for s in SERVICIOS:
            resp = self.client.get(reverse("servicios:detalle", args=[s.slug]))
            self.assertEqual(resp.status_code, 200, f"Falló {s.slug}")
            html = resp.content.decode("utf-8")
            self.assertIn(s.nombre, html)
            self.assertIn(f'href="{s.url_contacto}"', html)
            m_title = re.search(r"<title>([^<]+)</title>", html)
            m_desc = re.search(r'<meta name="description" content="([^"]+)"', html)
            self.assertIsNotNone(m_title)
            self.assertIsNotNone(m_desc)
            assert m_title and m_desc
            titulos.add(m_title.group(1))
            descripciones.add(m_desc.group(1))
        self.assertEqual(len(titulos), 8)
        self.assertEqual(len(descripciones), 8)

    def test_detalle_slug_inexistente_devuelve_404(self) -> None:
        resp = self.client.get("/servicios/no-existe-esta-solucion/")
        self.assertEqual(resp.status_code, 404)

    def test_tecnologia_propia_lista_siete_proyectos_lab(self) -> None:
        resp = self.client.get(reverse("servicios:tecnologia"))
        self.assertEqual(resp.status_code, 200)
        html = resp.content.decode("utf-8")
        for nombre in ("Agnara", "KronDocs", "KronFlow", "KronShield", "KronForge", "KronLearn", "KronPlan"):
            self.assertIn(nombre, html)
