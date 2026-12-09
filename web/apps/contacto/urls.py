from django.urls import URLPattern, path

from apps.contacto import views

app_name = "contacto"

urlpatterns: list[URLPattern] = [
    path("", views.formulario, name="formulario"),
    path("gracias/", views.gracias, name="gracias"),
]
