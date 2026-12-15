"""Pruebas QA de cobertura de rutas públicas, seguridad y consistencia v2 (BSK-070, BSK-072)."""

import ast
import json
import re
from pathlib import Path

from django.conf import settings
from django.test import TestCase

from apps.beaif.content import rutas as beaif_rutas
from apps.servicios.content import SERVICIOS

BASE_DIR = Path(settings.BASE_DIR)
TEMPLATES_DIR = BASE_DIR / "templates"
CSS_DIR = BASE_DIR / "static" / "css"

RUTAS_HTML_PUBLICAS: tuple[str, ...] = (
    "/",
    "/servicios/",
    *(s.url for s in SERVICIOS),
    "/tecnologia-propia/",
    "/empresa/",
    "/cultura/",
    "/contacto/",
    "/privacidad/",
    "/terminos/",
    "/accesibilidad/",
    *beaif_rutas(),
)

RUTAS_TECNICAS_PUBLICAS: tuple[str, ...] = (
    "/robots.txt",
    "/sitemap.xml",
    "/llms.txt",
    "/humans.txt",
    "/.well-known/security.txt",
)

INLINE_STYLE_RE = re.compile(r"\bstyle\s*=", re.IGNORECASE)
INLINE_EVENT_RE = re.compile(r"\bon[a-z]{2,}\s*=", re.IGNORECASE)
HEX_COLOR_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")
GOOGLE_FONTS_RE = re.compile(r"fonts\.(?:googleapis|gstatic)\.com", re.IGNORECASE)
PLACEHOLDER_RE = re.compile(r"\[[^\]]{3,}\]|\bPENDIENTE\b|\bPOR CONFIRMAR\b", re.IGNORECASE)
JSON_LD_RE = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.DOTALL)
H1_RE = re.compile(r"<h1\b", re.IGNORECASE)
DJANGO_TAG_RE = re.compile(r"\{[%#{].*?[%#}]\}", re.DOTALL)


class CoberturaRutasPublicasTests(TestCase):
    """BSK-070: estado, metadatos y cabeceras de seguridad en todas las rutas públicas de 04 §3."""

    def _verificar_cabeceras_seguridad(self, resp, ruta: str) -> None:
        csp = resp.get("Content-Security-Policy", "")
        self.assertIn("default-src 'self'", csp, f"CSP faltante en {ruta}")
        self.assertNotIn("unsafe-inline", csp, f"CSP con unsafe-inline en {ruta}")
        self.assertIn("camera=()", resp.get("Permissions-Policy", ""), f"Permissions-Policy en {ruta}")
        self.assertEqual(resp.get("Cross-Origin-Opener-Policy"), "same-origin", f"COOP en {ruta}")
        self.assertEqual(resp.get("X-Content-Type-Options"), "nosniff", f"nosniff en {ruta}")
        self.assertEqual(resp.get("X-Frame-Options"), "DENY", f"X-Frame-Options en {ruta}")

    def test_todas_las_rutas_html_publicas_cumplen_metadatos_y_seguridad(self) -> None:
        for ruta in RUTAS_HTML_PUBLICAS:
            with self.subTest(ruta=ruta):
                resp = self.client.get(ruta)
                self.assertEqual(resp.status_code, 200)
                self._verificar_cabeceras_seguridad(resp, ruta)

                html = resp.content.decode("utf-8")
                self.assertIn('<html lang="en"' if ruta.startswith("/en/") else '<html lang="es-CL"', html)
                self.assertRegex(html, r"<title>[^<]+</title>")
                self.assertRegex(html, r'<meta name="description" content="[^"]+">')
                self.assertRegex(html, r'<link rel="canonical" href="https://blandskron\.cl/[^"]*">')
                self.assertIn('<main id="contenido"', html)
                self.assertEqual(len(H1_RE.findall(html)), 1, f"Debe haber exactamente un <h1> en {ruta}")

                bloques_ld = JSON_LD_RE.findall(html)
                self.assertGreaterEqual(len(bloques_ld), 1, f"Falta JSON-LD en {ruta}")
                for bloque in bloques_ld:
                    parsed = json.loads(bloque)
                    self.assertEqual(parsed.get("@context"), "https://schema.org")

    def test_todas_las_rutas_tecnicas_responden_200_con_seguridad(self) -> None:
        for ruta in RUTAS_TECNICAS_PUBLICAS:
            with self.subTest(ruta=ruta):
                resp = self.client.get(ruta)
                self.assertEqual(resp.status_code, 200)
                self._verificar_cabeceras_seguridad(resp, ruta)


class ConsistenciaEditorialYCSPTests(TestCase):
    """BSK-072: consistencia v2, CSP sin inline, sin hex fuera de tokens y sin marcadores."""

    def test_cero_estilos_en_linea_y_manejadores_js_en_plantillas(self) -> None:
        for plantilla in sorted(TEMPLATES_DIR.rglob("*.html")):
            contenido = plantilla.read_text(encoding="utf-8")
            rel = plantilla.relative_to(BASE_DIR)
            self.assertIsNone(
                INLINE_STYLE_RE.search(contenido),
                f"Atributo style= prohibido encontrado en {rel}",
            )
            self.assertIsNone(
                INLINE_EVENT_RE.search(contenido),
                f"Manejador on*= prohibido encontrado en {rel}",
            )

    def test_cero_colores_hex_fuera_de_tokens_css(self) -> None:
        for css_file in sorted(CSS_DIR.glob("*.css")):
            if css_file.name == "tokens.css":
                continue
            contenido = css_file.read_text(encoding="utf-8")
            coincidencias = HEX_COLOR_RE.findall(contenido)
            self.assertEqual(
                coincidencias,
                [],
                f"Colores hexadecimales fuera de tokens.css en {css_file.name}: {coincidencias}",
            )

    def test_cero_referencias_a_google_fonts_cdn(self) -> None:
        archivos = [*TEMPLATES_DIR.rglob("*.html"), *CSS_DIR.glob("*.css")]
        for archivo in sorted(archivos):
            contenido = archivo.read_text(encoding="utf-8")
            self.assertIsNone(
                GOOGLE_FONTS_RE.search(contenido),
                f"Referencia a Google Fonts CDN en {archivo.relative_to(BASE_DIR)}",
            )

    def test_cero_marcadores_pendientes_en_plantillas_y_content(self) -> None:
        for archivo in sorted(TEMPLATES_DIR.rglob("*.html")):
            contenido = archivo.read_text(encoding="utf-8")
            sin_tags = DJANGO_TAG_RE.sub("", contenido)
            sin_atributos = re.sub(
                r"\[(?:hidden|disabled|open|aria-[a-z-]+|data-[a-z-]+)[^\]]*\]", "", sin_tags
            )
            self.assertIsNone(
                PLACEHOLDER_RE.search(sin_atributos),
                f"Marcador pendiente encontrado en {archivo.relative_to(BASE_DIR)}",
            )

        arbol = ast.parse((BASE_DIR / "apps" / "servicios" / "content.py").read_text(encoding="utf-8"))
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Constant) and isinstance(nodo.value, str):
                self.assertIsNone(
                    PLACEHOLDER_RE.search(nodo.value),
                    f"Marcador pendiente encontrado en content.py: {nodo.value!r}",
                )
