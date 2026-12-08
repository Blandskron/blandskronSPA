import re

from django.conf import settings
from django.test import SimpleTestCase

HEX_COLOR_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")
PRIMITIVE_TOKEN_RE = re.compile(r"--([a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{6})\s*;")


def _relative_luminance(hex_color: str) -> float:
    rgb = [int(hex_color[i : i + 2], 16) / 255.0 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def _contrast_ratio(hex_a: str, hex_b: str) -> float:
    high, low = sorted((_relative_luminance(hex_a), _relative_luminance(hex_b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


class TokensCssTests(SimpleTestCase):
    def setUp(self):
        self.css_dir = settings.BASE_DIR / "static" / "css"
        self.tokens_path = self.css_dir / "tokens.css"

    def test_estructura_capas_temas_y_fallbacks(self):
        self.assertTrue(self.tokens_path.is_file())
        content = self.tokens_path.read_text(encoding="utf-8")
        self.assertIn("@layer tokens, base, components, pages;", content)
        self.assertIn("@layer tokens", content)
        self.assertIn(':root[data-theme="light"]', content)
        self.assertIn(':root[data-theme="dark"]', content)
        self.assertIn("@media (prefers-color-scheme: dark)", content)
        self.assertIn(':root:not([data-theme="light"])', content)
        self.assertIn("size-adjust:", content)
        self.assertIn("ascent-override:", content)

    def test_contrastes_coinciden_con_tabla_normativa(self):
        content = self.tokens_path.read_text(encoding="utf-8")
        primitives = dict(PRIMITIVE_TOKEN_RE.findall(content))

        expected_pairs = (
            ("grafito-500", "papel-50", 5.0),
            ("cobre-600", "papel-50", 5.4),
            ("cobre-600", "papel-100", 5.0),
            ("ciano-100", "ciano-950", 13.5),
            ("ciano-300", "ciano-950", 8.0),
            ("cobre-300", "ciano-950", 6.1),
            ("senal-ok-claro", "papel-50", 4.5),
            ("senal-error-claro", "papel-50", 4.5),
            ("senal-aviso-claro", "papel-50", 4.5),
            ("senal-ok-oscuro", "ciano-950", 4.5),
            ("senal-error-oscuro", "ciano-950", 4.5),
            ("senal-aviso-oscuro", "ciano-950", 4.5),
        )
        for fg, bg, expected in expected_pairs:
            self.assertIn(fg, primitives, f"Falta el primitivo --{fg}")
            self.assertIn(bg, primitives, f"Falta el primitivo --{bg}")
            ratio = _contrast_ratio(primitives[fg], primitives[bg])
            if expected > 4.5:
                self.assertAlmostEqual(
                    round(ratio, 1),
                    expected,
                    delta=0.1,
                    msg=f"Contraste --{fg} sobre --{bg} ({ratio:.2f}:1) difiere de {expected}:1",
                )
            else:
                self.assertGreaterEqual(
                    ratio,
                    4.5,
                    msg=f"Señal --{fg} sobre --{bg} ({ratio:.2f}:1) no cumple WCAG AA (4.5:1)",
                )

    def test_ningun_color_literal_fuera_de_tokens_css(self):
        for css_file in sorted(self.css_dir.glob("*.css")):
            if css_file.name == "tokens.css":
                continue
            matches = HEX_COLOR_RE.findall(css_file.read_text(encoding="utf-8"))
            self.assertEqual(
                matches,
                [],
                f"Se encontraron colores literales en {css_file.name}: {matches}",
            )
