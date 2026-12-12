"""Pruebas de BSK-057: acuse y notificación interna con tolerancia a fallos SMTP."""

import smtplib
from unittest import mock

from django.conf import settings
from django.core import mail
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from apps.contacto.emails import enviar_correos_contacto
from apps.contacto.models import Lead
from apps.contacto.tests.test_formulario import LOCMEM, datos_validos
from apps.contacto.views import AVISO_FALLO_SMTP


@override_settings(
    EMAIL_BACKEND=LOCMEM,
    CONTACT_NOTIFY_EMAIL="equipo@blandskron.test",
    DEFAULT_FROM_EMAIL="BLANDSKRON SpA <noreply@blandskron.test>",
    EMAIL_SUBJECT_PREFIX="[BLANDSKRON] ",
    SITE_URL="https://blandskron.cl",
)
class CorreosContactoTests(TestCase):
    def setUp(self) -> None:
        cache.clear()

    def _enviar_formulario(self, **extra: str):
        return self.client.post(reverse("contacto:formulario"), datos_validos(**extra), follow=True)

    def test_acuse_texto_y_html_y_notificacion_interna_con_enlace_admin(self):
        self._enviar_formulario()
        lead = Lead.objects.get()
        self.assertEqual(len(mail.outbox), 2)
        notificacion, acuse = mail.outbox

        self.assertEqual(acuse.subject, "[BLANDSKRON] Recibimos tu solicitud | Coordinemos una reunión")
        self.assertEqual(acuse.to, ["ana@empresa.cl"])
        self.assertEqual(acuse.reply_to, ["equipo@blandskron.test"])
        self.assertIn("Hola Ana Pérez", acuse.body)
        self.assertIn("RAG", acuse.body)
        self.assertIn(lead.mensaje, notificacion.body)
        html, mime = acuse.alternatives[0]
        self.assertEqual(mime, "text/html")
        self.assertIn("<strong>RAG</strong>", html)
        self.assertNotIn("style=", html)
        for parte in (acuse.body, html):
            self.assertNotIn("Copia de tu mensaje", parte)
            self.assertNotIn(lead.mensaje, parte)
            self.assertIn("+56 9 5646 0650", parte)
            self.assertIn("https://www.linkedin.com/company/blandskron/", parte)
            self.assertIn(settings.CONTACT_EMAIL_PUBLIC, parte)
        self.assertIn('href="tel:+56956460650"', html)
        self.assertIn('href="https://blandskron.cl/privacidad/"', html)

        self.assertEqual(notificacion.to, ["equipo@blandskron.test"])
        self.assertEqual(notificacion.reply_to, ["ana@empresa.cl"])
        self.assertIn("Nueva solicitud comercial: Ana Pérez (Empresa SpA)", notificacion.subject)
        for esperado in ("Gerenta TI", "+56 9 1234 5678", "/servicios/rag-y-conocimiento-corporativo/"):
            self.assertIn(esperado, notificacion.body)
        ruta_admin = reverse("admin:contacto_lead_change", args=[lead.pk])
        self.assertIn(f"https://blandskron.cl{ruta_admin}", notificacion.body)

    @override_settings(
        CONTACT_NOTIFY_EMAIL="noreply@blandskron.test",
        CONTACT_EMAIL_PUBLIC="comercial@blandskron.test",
    )
    def test_respuesta_al_correo_publico_si_el_destino_interno_es_el_remitente(self):
        self._enviar_formulario()
        notificacion, acuse = mail.outbox
        self.assertEqual(notificacion.to, ["noreply@blandskron.test"])
        self.assertEqual(acuse.reply_to, ["comercial@blandskron.test"])

    def test_imagenes_del_acuse_estan_integradas_en_la_alternativa_html(self):
        self._enviar_formulario()
        mensaje = mail.outbox[1].message()
        self.assertEqual(mensaje.get_content_type(), "multipart/alternative")
        texto, relacionado = mensaje.iter_parts()
        self.assertEqual(texto.get_content_type(), "text/plain")
        self.assertEqual(relacionado.get_content_type(), "multipart/related")
        html, logo, separador = relacionado.iter_parts()
        self.assertEqual(html.get_content_type(), "text/html")
        for imagen in (logo, separador):
            self.assertEqual(imagen.get_content_type(), "image/png")
            self.assertEqual(imagen.get_content_disposition(), "inline")
            self.assertTrue(imagen.get_payload(decode=True).startswith(b"\x89PNG"))
            self.assertIn("cid:" + imagen["Content-ID"].strip("<>"), html.get_content())

    def test_html_del_acuse_escapa_nombre_y_excluye_el_mensaje(self):
        self._enviar_formulario(nombre="Ana & Juan", mensaje="<script>alert('x')</script> necesitamos ayuda")
        acuse = mail.outbox[1]
        html = acuse.alternatives[0][0]
        self.assertNotIn("<script>", html)
        self.assertNotIn("&lt;script&gt;", html)
        self.assertIn("Ana &amp; Juan", html)

    def test_fallo_smtp_conserva_lead_registra_excepcion_y_avisa(self):
        with (
            mock.patch(
                "django.core.mail.EmailMessage.send",
                side_effect=smtplib.SMTPServerDisconnected("caído"),
            ),
            self.assertLogs("apps.contacto.emails", level="ERROR") as logs,
        ):
            response = self._enviar_formulario()

        self.assertEqual(Lead.objects.count(), 1)
        self.assertEqual(response.redirect_chain[-1][0], reverse("contacto:gracias"))
        self.assertIn(AVISO_FALLO_SMTP, response.content.decode("utf-8"))
        self.assertEqual(len(logs.records), 2)
        self.assertTrue(all(r.exc_info for r in logs.records))

    def test_fallo_solo_del_acuse_no_impide_la_notificacion(self):
        original = mail.EmailMessage.send

        def enviar(self, fail_silently=False):
            if self.to == ["ana@empresa.cl"]:
                raise OSError("conexión rechazada")
            return original(self, fail_silently=fail_silently)

        with (
            mock.patch("django.core.mail.EmailMessage.send", enviar),
            self.assertLogs("apps.contacto.emails", level="ERROR"),
        ):
            response = self._enviar_formulario()

        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, ["equipo@blandskron.test"])
        self.assertIn(AVISO_FALLO_SMTP, response.content.decode("utf-8"))

    def test_resultado_envio_y_asunto_sin_saltos_de_linea(self):
        lead = Lead.objects.create(
            nombre="Ana",
            correo="ana@empresa.cl",
            empresa="Línea 1\r\nBcc: otro@x.y",
            mensaje="Mensaje de prueba suficiente.",
            consentimiento_en="2026-12-09T10:00:00-03:00",
            version_politica="2026-12",
        )
        resultado = enviar_correos_contacto(lead)
        self.assertTrue(resultado.completo)
        self.assertNotIn("\n", mail.outbox[0].subject)
        self.assertNotIn("\r", mail.outbox[0].subject)

    def test_reutiliza_una_sola_conexion_smtp_y_tolera_fallo_al_abrir(self):
        lead = Lead.objects.create(
            nombre="Ana",
            correo="ana@empresa.cl",
            mensaje="Mensaje de prueba suficiente.",
            consentimiento_en="2026-12-09T10:00:00-03:00",
            version_politica="2026-12",
        )
        with mock.patch("apps.contacto.emails.get_connection", wraps=mail.get_connection) as mock_conn:
            resultado = enviar_correos_contacto(lead)
        self.assertTrue(resultado.completo)
        self.assertEqual(mock_conn.call_count, 1)

        conn_fallida = mock.MagicMock()
        conn_fallida.open.side_effect = OSError("timeout SMTP")
        with (
            mock.patch("apps.contacto.emails.get_connection", return_value=conn_fallida),
            self.assertLogs("apps.contacto.emails", level="ERROR"),
        ):
            resultado_err = enviar_correos_contacto(lead)
        self.assertFalse(resultado_err.acuse_enviado)
        self.assertFalse(resultado_err.notificacion_enviada)
