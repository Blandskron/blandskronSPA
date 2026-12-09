"""Administración de casos."""

from django.contrib import admin

from apps.casos.models import Caso


@admin.register(Caso)
class CasoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "cliente", "servicio", "anio", "autorizado_por_cliente", "publicado", "orden")
    list_editable = ("orden",)
    list_filter = ("publicado", "autorizado_por_cliente", "servicio")
    search_fields = ("titulo", "cliente", "sector")
    prepopulated_fields = {"slug": ("titulo",)}
