from django.test import SimpleTestCase, override_settings
from django.urls import reverse
from django.utils import timezone


class PlantillasE3Tests(SimpleTestCase):
    @override_settings(
        DEBUG=True,
        SITE_URL="https://blandskron.cl",
        SITE_NOINDEX=False,
        BLANDSKRON_WHATSAPP="",
    )
    def test_head_canonica_sin_www_footer_dinamico_y_sin_whatsapp_vacio(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")

        self.assertIn('<link rel="canonical" href="https://blandskron.cl/_cota/">', html)
        self.assertNotIn("https://www.blandskron.cl", html)
        self.assertIn(f"© {timezone.localdate().year} BLANDSKRON SpA.", html)
        self.assertIn('href="https://blandskron.com/" target="_blank" rel="noopener noreferrer"', html)
        self.assertNotIn("wa.me/", html)
        self.assertIn("js/theme.js", html)
        self.assertIn("js/site.js", html)
        self.assertNotIn("style=", html)

    @override_settings(
        DEBUG=True,
        SITE_NOINDEX=True,
        BLANDSKRON_WHATSAPP="+56956460650",
    )
    def test_site_noindex_fuerza_noindex_y_whatsapp_configurado_aparece_en_pie(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn('<meta name="robots" content="noindex, nofollow">', html)
        self.assertIn("https://wa.me/56956460650?text=", html)

    @override_settings(DEBUG=True)
    def test_cota_muestra_componentes_y_estados_de_formulario_accesibles(self):
        response = self.client.get(reverse("core:cota"))
        html = response.content.decode("utf-8")
        for expected in (
            'id="form-error-summary"',
            'aria-invalid="true"',
            'aria-describedby="id_correo-err"',
            "disabled",
            'class="chips"',
            'class="consent"',
            'class="solutions"',
            'class="platforms"',
            'class="cases"',
            'class="aviso aviso--ok"',
        ):
            self.assertIn(expected, html)
