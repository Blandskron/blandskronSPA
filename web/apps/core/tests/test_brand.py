import struct
import xml.etree.ElementTree as ET

from django.conf import settings
from django.template.loader import render_to_string
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse

EXPECTED_B_PATH_PREFIX = "M1.93614 11.418L11.377 16.1554"


def _png_dimensions(data: bytes) -> tuple[int, int]:
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", data[16:24])
    return width, height


class MarcaYFaviconsTests(SimpleTestCase):
    def setUp(self):
        self.brand_dir = settings.BASE_DIR / "static" / "brand"

    def test_logotipo_webp_y_favicons_existen_con_dimensiones_validas(self):
        for webp_name in ("blandskron-360.webp", "blandskron-720.webp"):
            data = (self.brand_dir / webp_name).read_bytes()
            self.assertEqual(data[:4], b"RIFF")
            self.assertEqual(data[8:12], b"WEBP")

        favicon_svg = (self.brand_dir / "favicon.svg").read_text(encoding="utf-8")
        ET.fromstring(favicon_svg)
        self.assertIn(EXPECTED_B_PATH_PREFIX, favicon_svg)

        self.assertEqual(_png_dimensions((self.brand_dir / "favicon.png").read_bytes()), (48, 48))
        self.assertEqual(_png_dimensions((self.brand_dir / "apple-touch-icon.png").read_bytes()), (180, 180))

    def test_componente_logo_renderiza_srcset_y_carga_diferida_opcional(self):
        eager = render_to_string("components/_logo.html")
        self.assertIn('class="brand"', eager)
        self.assertIn('class="logo"', eager)
        self.assertIn("blandskron-360.webp", eager)
        self.assertIn("blandskron-720.webp", eager)
        self.assertNotIn('loading="lazy"', eager)

        lazy = render_to_string("components/_logo.html", {"lazy": True, "href": "/inicio/"})
        self.assertIn('href="/inicio/"', lazy)
        self.assertIn('loading="lazy"', lazy)

    @override_settings(DEBUG=True)
    def test_cota_incluye_logotipo_y_enlaces_favicon(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn("brand/favicon.svg", html)
        self.assertIn("brand/favicon.png", html)
        self.assertIn("brand/apple-touch-icon.png", html)
        self.assertIn("brand/blandskron-360.webp", html)


class AdminBrandingTests(TestCase):
    def test_admin_login_muestra_logo_y_estilos_corporativos(self):
        response = self.client.get(reverse("admin:login"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn("BLANDSKRON SpA", html)
        self.assertIn("brand/blandskron-360.webp", html)
        self.assertIn("css/tokens.css", html)
        self.assertIn("css/admin.css", html)
        self.assertNotIn("style=", html)
