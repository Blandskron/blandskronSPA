"""Vistas principales del núcleo de blandskron.cl."""

from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render


def cota(request: HttpRequest) -> HttpResponse:
    if not settings.DEBUG:
        raise Http404
    tema = request.GET.get("tema", "").strip().lower()
    if tema not in {"light", "dark"}:
        tema = ""
    return render(
        request,
        "core/cota.html",
        {
            "tema": tema,
            "columnas": range(1, 13),
        },
    )
