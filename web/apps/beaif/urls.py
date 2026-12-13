from django.urls import URLPattern, path

from apps.beaif import views

app_name = "beaif"

urlpatterns: list[URLPattern] = [
    path("", views.portada, name="portada"),
    path("pilares/<slug:slug>/", views.pilar, name="pilar"),
    path("plantillas/", views.plantillas, name="plantillas"),
    path("registros/", views.registros, name="registros"),
    path("ciclo/", views.ciclo, name="ciclo"),
    path("estructura/", views.estructura, name="estructura"),
    path("referencias/", views.referencias, name="referencias"),
]
