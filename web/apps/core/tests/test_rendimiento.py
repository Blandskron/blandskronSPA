"""Pruebas del presupuesto de rendimiento, precargas y bloqueo de renderizado (BSK-063)."""

import re
from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import reverse

STATIC_DIR = Path(settings.BASE_DIR) / "static"


class PresupuestoRendimientoTests(TestCase):
    def test_peso_activos_sin_comprimir_dentro_de_presupuesto(self) -> None:
        fuentes_bytes = sum(p.stat().st_size for p in (STATIC_DIR / "fonts").glob("*.woff2"))
        css_bytes = sum(p.stat().st_size for p in (STATIC_DIR / "css").glob("*.css"))
        js_bytes = sum(p.stat().st_size for p in (STATIC_DIR / "js").glob("*.js"))
        theme_js_bytes = (STATIC_DIR / "js" / "theme.js").stat().st_size

        self.assertLessEqual(fuentes_bytes, 220 * 1024, f"Fuentes exceden 220 KB ({fuentes_bytes} B)")
        self.assertLessEqual(css_bytes, 90 * 1024, f"CSS excede 90 KB ({css_bytes} B)")
        self.assertLessEqual(js_bytes, 25 * 1024, f"JS excede 25 KB ({js_bytes} B)")
        self.assertLessEqual(theme_js_bytes, 4 * 1024, "theme.js síncrono debe pesar ≤ 4 KB")

    def test_cabeceras_cache_estaticos_inmutables_configuradas(self) -> None:
        self.assertEqual(settings.WHITENOISE_MAX_AGE, 31536000)

    def test_precargas_fuentes_y_scripts_no_bloqueantes_en_portada(self) -> None:
        html = self.client.get(reverse("core:inicio")).content.decode("utf-8")

        self.assertIn('rel="preload"', html)
        self.assertIn("manrope-var.woff2", html)
        self.assertIn("inter-var.woff2", html)

        scripts = re.findall(r"<script\b[^>]*>", html)
        for tag in scripts:
            if 'type="application/ld+json"' in tag:
                continue
            if "theme.js" in tag:
                # Único script síncrono permitido para evitar FOUC de tema
                continue
            self.assertIn("defer", tag, f"Script bloqueante sin defer: {tag}")
