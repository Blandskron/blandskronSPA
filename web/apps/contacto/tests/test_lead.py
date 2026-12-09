"""Pruebas de BSK-055: modelo Lead, exportación CSV del admin y comando purgar_leads."""

import codecs
from datetime import timedelta
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.contacto.management.commands.purgar_leads import CORREO_ANONIMIZADO
from apps.contacto.models import Lead


def crear_lead(**extra) -> Lead:
    datos = {
        "nombre": "Ana Pérez",
        "correo": "ana@empresa.cl",
        "empresa": "Empresa SpA",
        "necesidad": Lead.Necesidad.RAG,
        "mensaje": "Mensaje de prueba suficiente.",
        "consentimiento_en": timezone.now(),
        "version_politica": "2026-12",
    }
    datos.update(extra)
    return Lead.objects.create(**datos)


class LeadTests(TestCase):
    def test_str_y_valores_por_defecto(self):
        lead = crear_lead()
        self.assertEqual(str(lead), "Ana Pérez (Empresa SpA) · RAG")
        self.assertEqual(lead.estado, Lead.Estado.NUEVO)

    def test_exportacion_csv_utf8_con_bom_y_celdas_sanitizadas(self):
        crear_lead(nombre="=HYPERLINK(1)")
        admin = get_user_model().objects.create_superuser("admin", "a@b.cl", "clave-segura-123")
        self.client.force_login(admin)
        response = self.client.post(
            reverse("admin:contacto_lead_changelist"),
            {
                "action": "exportar_leads_csv",
                "_selected_action": list(Lead.objects.values_list("pk", flat=True)),
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.content.startswith(codecs.BOM_UTF8))
        contenido = response.content.decode("utf-8-sig")
        self.assertIn("Interés", contenido)
        self.assertIn("'=HYPERLINK(1)", contenido)

    def test_purgar_leads_anonimiza_solo_descartados_antiguos(self):
        antiguo = crear_lead(estado=Lead.Estado.DESCARTADO)
        reciente = crear_lead(estado=Lead.Estado.DESCARTADO, correo="b@empresa.cl")
        activo = crear_lead(estado=Lead.Estado.GANADO, correo="c@empresa.cl")
        hace_25_meses = timezone.now() - timedelta(days=25 * 30)
        Lead.objects.filter(pk__in=[antiguo.pk, activo.pk]).update(actualizado_en=hace_25_meses)

        call_command("purgar_leads", stdout=StringIO())

        antiguo.refresh_from_db()
        reciente.refresh_from_db()
        activo.refresh_from_db()
        self.assertEqual(antiguo.correo, CORREO_ANONIMIZADO)
        self.assertEqual(antiguo.empresa, "")
        self.assertEqual(reciente.correo, "b@empresa.cl")
        self.assertEqual(activo.correo, "c@empresa.cl")
