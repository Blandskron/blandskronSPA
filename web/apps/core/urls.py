from django.urls import URLPattern, path

from apps.core import views

app_name = "core"

urlpatterns: list[URLPattern] = [
    path("_cota/", views.cota, name="cota"),
]
