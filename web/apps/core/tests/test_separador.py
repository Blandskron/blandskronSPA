from django.conf import settings
from django.template.loader import render_to_string
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

EXPECTED_B_PATH_PREFIX = "M1.93614 11.418L11.377 16.1554"
EXPECTED_B_PATH_SUFFIX = "7.33745 30.8009 6.47707 31 5.61985 31Z"


class SeparadorBTests(SimpleTestCase):
    def test_plantilla_separador_tiene_proporcion_17x31_y_aria_hidden(self):
        rendered = render_to_string("components/_separador.html")
        self.assertIn('class="sep"', rendered)
        self.assertIn('aria-hidden="true"', rendered)
        self.assertIn('width="17"', rendered)
        self.assertIn('height="31"', rendered)
        self.assertIn('viewBox="0 0 17 31"', rendered)
        self.assertIn(EXPECTED_B_PATH_PREFIX, rendered)
        self.assertIn(EXPECTED_B_PATH_SUFFIX, rendered)

    def test_estilos_separador_usan_layer_components_y_tokens(self):
        css_path = settings.BASE_DIR / "static" / "css" / "components.css"
        self.assertTrue(css_path.is_file())
        content = css_path.read_text(encoding="utf-8")
        for fragment in (
            "@layer components",
            ".sep",
            ".sep-line",
            ".sep-mark",
            "var(--sep-line)",
            "var(--accent-text)",
        ):
            self.assertIn(fragment, content)

    @override_settings(DEBUG=True)
    def test_separador_se_muestra_en_cota(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn("components.css", html)
        self.assertIn('class="sep"', html)
