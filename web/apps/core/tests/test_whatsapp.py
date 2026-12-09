"""Pruebas de BSK-058: WhatsApp configurable (E.164), context processor y botón flotante."""

import os
import subprocess
import sys

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.test import TestCase, override_settings
from django.urls import reverse

from config.context_processors import construir_whatsapp_url, formatear_whatsapp_legible
from config.whatsapp import validar_whatsapp_configurado


class WhatsappTests(TestCase):
    def test_validacion_e164(self):
        self.assertEqual(validar_whatsapp_configurado(""), "")
        self.assertEqual(validar_whatsapp_configurado("  "), "")
        self.assertEqual(validar_whatsapp_configurado(" +56956460650 "), "+56956460650")
        for invalido in ("56956460650", "+56 9 5646 0650", "+0123456789", "+5691", "+56abc12345"):
            with self.assertRaises(ImproperlyConfigured):
                validar_whatsapp_configurado(invalido)

    def test_url_y_formato_legible(self):
        self.assertEqual(construir_whatsapp_url(""), "")
        url = construir_whatsapp_url("+56956460650")
        self.assertTrue(url.startswith("https://wa.me/56956460650?text="))
        self.assertIn("Hola%2C%20quiero%20agendar", url)
        self.assertEqual(formatear_whatsapp_legible("+56956460650"), "+56 9 5646 0650")

    @override_settings(BLANDSKRON_WHATSAPP="")
    def test_sin_numero_no_hay_enlaces_wa_me(self):
        html = self.client.get(reverse("contacto:formulario")).content.decode("utf-8")
        self.assertNotIn("wa.me", html)
        self.assertNotIn("wa-flotante", html)

    @override_settings(BLANDSKRON_WHATSAPP="+56956460650")
    def test_con_numero_aparece_boton_flotante_y_lista_de_contacto(self):
        html = self.client.get(reverse("contacto:formulario")).content.decode("utf-8")
        self.assertIn('class="wa-flotante"', html)
        self.assertIn("whatsapp-glyph.svg#whatsapp", html)
        self.assertIn("+56 9 5646 0650", html)
        self.assertGreaterEqual(html.count("https://wa.me/56956460650?text="), 3)

    def test_numero_invalido_falla_temprano_al_arrancar(self):
        env = os.environ.copy()
        env.update({"BLANDSKRON_WHATSAPP": "56912345678", "DJANGO_DEBUG": "true"})
        proc = subprocess.run(
            [sys.executable, "manage.py", "check"],
            cwd=settings.BASE_DIR,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("BLANDSKRON_WHATSAPP", proc.stderr)
