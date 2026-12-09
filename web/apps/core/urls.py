from django.urls import URLPattern, path

from apps.core import views

app_name = "core"

urlpatterns: list[URLPattern] = [
    path("", views.inicio, name="inicio"),
    path("empresa/", views.empresa, name="empresa"),
    path("privacidad/", views.privacidad, name="privacidad"),
    path("terminos/", views.terminos, name="terminos"),
    path("accesibilidad/", views.accesibilidad, name="accesibilidad"),
    path("_cota/", views.cota, name="cota"),
]
