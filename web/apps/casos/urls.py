from django.urls import URLPattern, path

from apps.casos import views

app_name = "casos"

urlpatterns: list[URLPattern] = [
    path("", views.indice, name="indice"),
    path("<slug:slug>/", views.detalle, name="detalle"),
]
