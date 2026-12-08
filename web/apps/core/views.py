"""Vistas principales del núcleo de blandskron.cl."""

from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

SPRITE_ICONS = (
    "flecha-der",
    "flecha-abajo",
    "externo",
    "ok",
    "simbolo-b",
    "documento",
    "capas",
    "buscar",
    "agente",
    "rayo",
    "equipo",
    "engranaje",
    "caja",
    "brujula",
    "sol",
    "luna",
    "correo",
    "menu",
    "cerrar",
    "mas",
    "alerta",
    "monitor",
    "descargar",
)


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
            "iconos": SPRITE_ICONS,
        },
    )
