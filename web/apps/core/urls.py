from django.urls import URLPattern, path
from django.views.generic.base import RedirectView

from apps.core import views

app_name = "core"

urlpatterns: list[URLPattern] = [
    path("", views.inicio, name="inicio"),
    path("empresa/", views.empresa, name="empresa"),
    path("cultura/", views.cultura, name="cultura"),
    path("privacidad/", views.privacidad, name="privacidad"),
    path("terminos/", views.terminos, name="terminos"),
    path("accesibilidad/", views.accesibilidad, name="accesibilidad"),
    path("sitemap.xml", views.sitemap_xml, name="sitemap"),
    path("robots.txt", views.robots_txt, name="robots"),
    path("llms.txt", views.llms_txt, name="llms"),
    path("humans.txt", views.humans_txt, name="humans"),
    path(".well-known/security.txt", views.security_txt, name="security_txt"),
    # Redirecciones 301 de compatibilidad con el sitio estático previo (BSK-061)
    path("index.html", RedirectView.as_view(url="/", permanent=True), name="redirect_index"),
    path(
        "privacidad/index.html",
        RedirectView.as_view(url="/privacidad/", permanent=True),
        name="redirect_privacidad",
    ),
    path(
        "terminos/index.html",
        RedirectView.as_view(url="/terminos/", permanent=True),
        name="redirect_terminos",
    ),
    path("_cota/", views.cota, name="cota"),
]
