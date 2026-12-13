"""Vistas de BEAIF. Usan el layout especial compartido con KronCode (templates/especial/)."""

from typing import Any

from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_safe

from apps.beaif import content as c
from apps.core.seo import schema_pagina_interior

NOMBRE = "BEAIF"
DESCRIPCION = (
    "Marco abierto de BLANDSKRON SpA para la estrategia, gobernanza, implementación, adopción y "
    "mejora continua de la inteligencia artificial en las organizaciones."
)


def especial_context() -> dict[str, Any]:
    """Datos del header y footer especiales para BEAIF."""
    r = c.RUTA
    return {
        "nombre": NOMBRE,
        "inicio": r,
        "descripcion": DESCRIPCION,
        "nav": [
            (r + "plantillas/", "Plantillas"),
            (r + "registros/", "Registros"),
            (r + "ciclo/", "Ciclo"),
            (r + "referencias/", "Referencias"),
        ],
        "cta": ("/contacto/?necesidad=consultoria", "Conversemos"),
        "columnas": [
            (
                "Framework",
                [("Pilares", r + "#pilares"), ("Ciclo", r + "ciclo/"), ("Estructura", r + "estructura/")],
            ),
            (
                "Recursos",
                [
                    ("Plantillas", r + "plantillas/"),
                    ("Registros", r + "registros/"),
                    ("Referencias", r + "referencias/"),
                ],
            ),
            (
                "Legal",
                [
                    ("Licencia " + c.LICENCIA[0], c.LICENCIA[1]),
                    ("Privacidad", "/privacidad/"),
                    ("Términos", "/terminos/"),
                ],
            ),
        ],
        "pie": f"{NOMBRE} es un marco abierto de BLANDSKRON SpA bajo licencia {c.LICENCIA[0]}.",
    }


def _render(
    request: HttpRequest,
    plantilla: str,
    titulo: str,
    descripcion: str,
    migas: tuple[tuple[str, str], ...],
    **extra: Any,
) -> HttpResponse:
    contexto = {
        "especial": especial_context(),
        "titulo": titulo,
        "page_title": f"{titulo} · {NOMBRE} | BLANDSKRON SpA",
        "page_description": descripcion,
        "structured_data": schema_pagina_interior((("Inicio", "/"), (NOMBRE, c.RUTA), *migas)),
        "aviso": c.AVISO_INDEPENDENCIA,
        "licencia": c.LICENCIA,
        "guia": c.GUIA,
        **extra,
    }
    return render(request, plantilla, contexto)


@require_safe
def portada(request: HttpRequest) -> HttpResponse:
    return _render(
        request,
        "beaif/portada.html",
        "BLANDSKRON Enterprise AI Framework",
        DESCRIPCION,
        (),
        pilares=c.PILARES,
        independencia=c.INDEPENDENCIA,
        principios_openai=c.PRINCIPIOS_OPENAI,
        pasos=c.PASOS,
        principios=c.PRINCIPIOS_BEAIF,
        totales=c.TOTALES,
    )


@require_safe
def pilar(request: HttpRequest, slug: str) -> HttpResponse:
    actual = c.pilar_por_slug(slug)
    if actual is None:
        raise Http404("Pilar inexistente")
    indice = c.PILARES.index(actual)
    plantillas, registros = c.relacionados(actual)
    return _render(
        request,
        "beaif/pilar.html",
        f"Pilar {actual.numero} · {actual.titulo}",
        actual.proposito,
        ((actual.titulo, actual.url),),
        pilar=actual,
        plantillas=plantillas,
        registros=registros,
        anterior=c.PILARES[indice - 1] if indice > 0 else None,
        siguiente=c.PILARES[indice + 1] if indice + 1 < len(c.PILARES) else None,
    )


@require_safe
def plantillas(request: HttpRequest) -> HttpResponse:
    return _render(
        request,
        "beaif/catalogo.html",
        "Plantillas",
        "Veinte plantillas para aplicar el framework de forma consistente en cada iniciativa de IA.",
        (("Plantillas", c.RUTA + "plantillas/"),),
        elementos=c.PLANTILLAS,
        etapas=c.ETAPAS,
        entrada=(
            "Los documentos corporativos definen cómo actúa la organización. Las plantillas aplican esas "
            "definiciones a cada iniciativa, siempre con la misma estructura."
        ),
    )


@require_safe
def registros(request: HttpRequest) -> HttpResponse:
    return _render(
        request,
        "beaif/catalogo.html",
        "Registros",
        "Quince registros permanentes para mantener visibilidad sobre la IA en tu organización.",
        (("Registros", c.RUTA + "registros/"),),
        elementos=c.REGISTROS,
        etapas=c.ETAPAS,
        entrada=(
            "Los registros se mantienen vivos mientras la organización usa IA. Puedes llevarlos en una "
            "planilla, una plataforma de gobierno, una base de datos o una aplicación interna."
        ),
    )


@require_safe
def ciclo(request: HttpRequest) -> HttpResponse:
    return _render(
        request,
        "beaif/ciclo.html",
        "Ciclo de implementación",
        "Diez pasos permanentes para implementar IA y cuatro etapas para construir la documentación.",
        (("Ciclo", c.RUTA + "ciclo/"),),
        pasos=c.PASOS,
        etapas=c.ETAPAS,
        pilares=c.PILARES,
    )


@require_safe
def estructura(request: HttpRequest) -> HttpResponse:
    return _render(
        request,
        "beaif/estructura.html",
        "Estructura de cada documento",
        "Las veinte secciones que comparten los documentos del framework.",
        (("Estructura", c.RUTA + "estructura/"),),
        secciones=c.ESTRUCTURA,
    )


@require_safe
def referencias(request: HttpRequest) -> HttpResponse:
    return _render(
        request,
        "beaif/referencias.html",
        "Referencias",
        "Estándares y marcos internacionales que complementan BEAIF.",
        (("Referencias", c.RUTA + "referencias/"),),
        referencias=c.REFERENCIAS,
    )
