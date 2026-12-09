"""Vistas públicas de casos (404 mientras haya menos de 2 casos publicados, `D-03`)."""

from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from apps.casos.models import Caso, casos_visibles
from apps.core.seo import schema_pagina_interior


def _exigir_casos_visibles() -> None:
    if not casos_visibles():
        raise Http404("Sección de casos no disponible.")


def indice(request: HttpRequest) -> HttpResponse:
    _exigir_casos_visibles()
    return render(
        request,
        "casos/indice.html",
        {
            "casos": Caso.objects.publicados(),
            "page_title": "Casos · Del problema al resultado | BLANDSKRON SpA",
            "page_description": (
                "Casos de BLANDSKRON SpA en IA, RAG, automatización y software, publicados con "
                "autorización de cada cliente."
            ),
            "seccion_activa": "casos",
            "structured_data": schema_pagina_interior((("Inicio", "/"), ("Casos", "/casos/"))),
        },
    )


def detalle(request: HttpRequest, slug: str) -> HttpResponse:
    _exigir_casos_visibles()
    caso = get_object_or_404(Caso.objects.publicados(), slug=slug)
    return render(
        request,
        "casos/detalle.html",
        {
            "caso": caso,
            "page_title": f"{caso.titulo} · Casos | BLANDSKRON SpA",
            "page_description": caso.desafio[:155],
            "seccion_activa": "casos",
            "structured_data": schema_pagina_interior(
                (("Inicio", "/"), ("Casos", "/casos/"), (caso.titulo, caso.get_absolute_url()))
            ),
        },
    )
