from django.conf import settings
from django.test import SimpleTestCase, override_settings
from django.urls import reverse


class BaseCssYCotaTests(SimpleTestCase):
    def test_base_css_usa_layer_base_y_reglas_requeridas(self):
        base_css = (settings.BASE_DIR / "static" / "css" / "base.css").read_text(encoding="utf-8")
        for fragment in (
            "@layer base",
            ".wrap",
            ".eyebrow",
            ".h-xl",
            ".h-l",
            ".lead",
            ":focus-visible",
            ".sr-only",
            ".skip",
            "::selection",
            "prefers-reduced-motion: reduce",
        ):
            self.assertIn(fragment, base_css)

    @override_settings(DEBUG=True)
    def test_cota_responde_200_en_debug_y_sin_estilos_en_linea(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn('lang="es-CL"', html)
        self.assertIn("manrope-var.woff2", html)
        self.assertIn("inter-var.woff2", html)
        self.assertIn("tokens.css", html)
        self.assertIn("base.css", html)
        self.assertNotIn("style=", html)

    @override_settings(DEBUG=True)
    def test_cota_permite_forzar_tema_claro_u_oscuro(self):
        resp_dark = self.client.get(reverse("core:cota"), {"tema": "dark"})
        self.assertEqual(resp_dark.status_code, 200)
        self.assertIn('data-theme="dark"', resp_dark.content.decode("utf-8"))

    @override_settings(DEBUG=False)
    def test_cota_404_en_produccion(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 404)
