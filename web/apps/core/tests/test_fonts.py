from django.conf import settings
from django.test import SimpleTestCase
from fontTools.ttLib import TTFont

EXPECTED_FONTS = (
    "archivo-var.woff2",
    "source-serif-4-var.woff2",
    "source-serif-4-italic-var.woff2",
    "plex-mono-400.woff2",
    "plex-mono-500.woff2",
)

EXPECTED_LICENSES = (
    "archivo-OFL.txt",
    "source-serif-4-OFL.txt",
    "ibm-plex-mono-OFL.txt",
)

SPANISH_CHARS = "áéíóúÁÉÍÓÚñÑüÜ¿¡«»·©0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


class FuentesAutohospedadasTests(SimpleTestCase):
    def setUp(self):
        self.fonts_dir = settings.BASE_DIR / "static" / "fonts"

    def test_archivos_woff2_licencias_y_readme_existen(self):
        for filename in EXPECTED_FONTS:
            path = self.fonts_dir / filename
            self.assertTrue(path.is_file(), f"Falta la fuente {filename}")
        for lic in EXPECTED_LICENSES:
            path = self.fonts_dir / "licencias" / lic
            self.assertTrue(path.is_file(), f"Falta la licencia {lic}")
        self.assertTrue((self.fonts_dir / "README.md").is_file())

    def test_peso_total_menor_o_igual_a_220_kb(self):
        total_bytes = sum((self.fonts_dir / name).stat().st_size for name in EXPECTED_FONTS)
        self.assertLessEqual(total_bytes, 220 * 1000)

    def test_cobertura_espanol_y_ejes_variables(self):
        for filename in EXPECTED_FONTS:
            with TTFont(self.fonts_dir / filename) as font:
                cmap = font.getBestCmap()
                self.assertIsNotNone(cmap)
                for char in SPANISH_CHARS:
                    self.assertIn(
                        ord(char),
                        cmap,
                        f"El carácter '{char}' (U+{ord(char):04X}) falta en {filename}",
                    )

        with TTFont(self.fonts_dir / "archivo-var.woff2") as archivo:
            axes = {a.axisTag: (a.minValue, a.maxValue) for a in archivo["fvar"].axes}
            self.assertEqual(axes["wght"], (100.0, 900.0))
            self.assertEqual(axes["wdth"], (62.0, 125.0))

        with TTFont(self.fonts_dir / "source-serif-4-var.woff2") as serif:
            axes = {a.axisTag: (a.minValue, a.maxValue) for a in serif["fvar"].axes}
            self.assertEqual(axes["opsz"], (8.0, 60.0))
            self.assertEqual(axes["wght"], (400.0, 600.0))

        with TTFont(self.fonts_dir / "source-serif-4-italic-var.woff2") as serif_italic:
            axes = {a.axisTag: (a.minValue, a.maxValue) for a in serif_italic["fvar"].axes}
            self.assertEqual(axes["opsz"], (8.0, 60.0))
