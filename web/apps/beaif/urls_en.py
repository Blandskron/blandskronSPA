"""Rutas de BEAIF en inglés, incluidas en /en/beaif/."""

from django.urls import URLPattern, path

from apps.beaif import views

app_name = "beaif_en"
EN = {"lang": "en"}

urlpatterns: list[URLPattern] = [
    path("", views.portada, EN, name="portada"),
    path("pillars/<slug:slug>/", views.pilar, EN, name="pilar"),
    path("templates/", views.plantillas, EN, name="plantillas"),
    path("registers/", views.registros, EN, name="registros"),
    path("cycle/", views.ciclo, EN, name="ciclo"),
    path("structure/", views.estructura, EN, name="estructura"),
    path("references/", views.referencias, EN, name="referencias"),
]
