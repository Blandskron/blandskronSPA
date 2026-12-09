"""Administración de leads de contacto con exportación CSV segura (UTF-8 con BOM)."""

import codecs
import csv

from django.contrib import admin
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.utils import timezone

from apps.contacto.models import Lead

CSV_DANGEROUS_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def _sanitizar_celda_csv(valor: object) -> str:
    texto = "" if valor is None else str(valor)
    if texto.startswith(CSV_DANGEROUS_PREFIXES):
        return f"'{texto}"
    return texto


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("nombre", "empresa", "correo", "necesidad", "estado", "creado_en")
    list_editable = ("estado",)
    list_filter = ("estado", "necesidad", "creado_en")
    search_fields = ("nombre", "correo", "empresa", "cargo")
    readonly_fields = ("consentimiento_en", "version_politica", "creado_en", "actualizado_en")
    actions = ("exportar_leads_csv",)
    fieldsets = (
        (
            "Datos del contacto",
            {
                "fields": ("nombre", "correo", "empresa", "cargo", "telefono"),
            },
        ),
        (
            "Solicitud comercial",
            {
                "fields": ("necesidad", "mensaje", "origen"),
            },
        ),
        (
            "Seguimiento interno",
            {
                "fields": ("estado", "notas"),
            },
        ),
        (
            "Cumplimiento y trazabilidad",
            {
                "fields": ("consentimiento_en", "version_politica", "creado_en", "actualizado_en"),
            },
        ),
    )

    @admin.action(description="Exportar leads seleccionados a CSV (Excel UTF-8)")
    def exportar_leads_csv(self, request: HttpRequest, queryset: QuerySet[Lead]) -> HttpResponse:
        fecha = timezone.localdate().isoformat()
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = f'attachment; filename="leads-blandskron-{fecha}.csv"'
        response.write(codecs.BOM_UTF8.decode("utf-8"))

        writer = csv.writer(response)
        writer.writerow(
            [
                "ID",
                "Fecha creación",
                "Nombre",
                "Correo",
                "Empresa",
                "Cargo",
                "Teléfono",
                "Interés",
                "Estado",
                "Origen",
                "Versión política",
                "Mensaje",
                "Notas internas",
            ]
        )
        for lead in queryset.order_by("-creado_en"):
            writer.writerow(
                [
                    lead.pk,
                    timezone.localtime(lead.creado_en).isoformat(timespec="seconds"),
                    _sanitizar_celda_csv(lead.nombre),
                    _sanitizar_celda_csv(lead.correo),
                    _sanitizar_celda_csv(lead.empresa),
                    _sanitizar_celda_csv(lead.cargo),
                    _sanitizar_celda_csv(lead.telefono),
                    _sanitizar_celda_csv(lead.get_necesidad_display()),
                    _sanitizar_celda_csv(lead.get_estado_display()),
                    _sanitizar_celda_csv(lead.origen),
                    _sanitizar_celda_csv(lead.version_politica),
                    _sanitizar_celda_csv(lead.mensaje),
                    _sanitizar_celda_csv(lead.notas),
                ]
            )
        return response
