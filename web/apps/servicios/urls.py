from django.urls import URLPattern, path

from apps.servicios import views

app_name = "servicios"

urlpatterns: list[URLPattern] = [
    path("servicios/", views.indice, name="indice"),
    path("servicios/<slug:slug>/", views.detalle, name="detalle"),
    path("tecnologia-propia/", views.tecnologia, name="tecnologia"),
]
