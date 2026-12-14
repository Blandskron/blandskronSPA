"""Vistas de BEAIF en español (/beaif/) e inglés (/en/beaif/).

Usan el layout especial compartido con KronCode (templates/especial/) y las mismas plantillas en ambos
idiomas: los textos vienen de `content` o `content_en` según `lang`.
"""

from types import ModuleType
from typing import Any

from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.decorators.http import require_safe

from apps.beaif import content as es
from apps.beaif import content_en as en
from apps.core.seo import schema_pagina_interior

NOMBRE = "BEAIF"
IDIOMAS: dict[str, ModuleType] = {"es": es, "en": en}


def _otro(lang: str) -> ModuleType:
    return en if lang == "es" else es


def especial_context(lang: str = "es", alterna: str | None = None) -> dict[str, Any]:
    """Datos del header y footer especiales para BEAIF en el idioma pedido."""
    c = IDIOMAS[lang]
    r, s, e = c.RUTA, c.SECCIONES, c.ESPECIAL
    nav = e["nav"]
    enlaces = e["enlaces"]
    contexto = {
        "nombre": NOMBRE,
        "inicio": r,
        "descripcion": c.DESCRIPCION,
        "nav": [
            (r + s["plantillas"], nav[0]),
            (r + s["registros"], nav[1]),
            (r + s["ciclo"], nav[2]),
            (r + s["referencias"], nav[3]),
        ],
        "cta": ("/contacto/?necesidad=consultoria", e["cta"]),
        "columnas": [
            (
                e["columnas"][0],
                [
                    (enlaces["pilares"], r + "#pilares"),
                    (enlaces["ciclo"], r + s["ciclo"]),
                    (enlaces["estructura"], r + s["estructura"]),
                ],
            ),
            (
                e["columnas"][1],
                [
                    (enlaces["plantillas"], r + s["plantillas"]),
                    (enlaces["registros"], r + s["registros"]),
                    (enlaces["referencias"], r + s["referencias"]),
                ],
            ),
            (
                e["columnas"][2],
                [
                    (f"{enlaces['licencia']} {c.LICENCIA[0]}", c.LICENCIA[1]),
                    (enlaces["privacidad"], "/privacidad/"),
                    (enlaces["terminos"], "/terminos/"),
                ],
            ),
        ],
        "pie": e["pie"].format(nombre=NOMBRE, licencia=c.LICENCIA[0]),
    }
    if alterna:
        codigo, etiqueta = e["idioma"]
        contexto["idioma"] = {"url": alterna, "lang": codigo, "label": etiqueta}
    return contexto


def _render(
    request: HttpRequest,
    lang: str,
    plantilla: str,
    titulo: str,
    descripcion: str,
    migas: tuple[tuple[str, str], ...],
    alterna: str,
    **extra: Any,
) -> HttpResponse:
    c = IDIOMAS[lang]
    propia = request.path
    alternativas = {lang: propia, _otro(lang).TEXTOS["lang"]: alterna}
    contexto = {
        "especial": especial_context(lang, alterna),
        "t": c.TEXTOS,
        "rutas": {k: c.RUTA + v for k, v in c.SECCIONES.items()},
        "english": lang == "en",
        "language": "en" if lang == "en" else "es-CL",
        "canonical_url": settings.SITE_URL.rstrip("/") + propia,
        "alternatives": {k: alternativas[k] for k in ("es", "en")},
        "titulo": titulo,
        "page_title": f"{titulo} · {NOMBRE} | BLANDSKRON SpA",
        "page_description": descripcion,
        "structured_data": schema_pagina_interior(((c.TEXTOS["inicio"], "/"), (NOMBRE, c.RUTA), *migas)),
        "aviso": c.AVISO_INDEPENDENCIA,
        "licencia": c.LICENCIA,
        "guia": c.GUIA,
        **extra,
    }
    return render(request, plantilla, contexto)


@require_safe
def portada(request: HttpRequest, lang: str = "es") -> HttpResponse:
    c = IDIOMAS[lang]
    return _render(
        request,
        lang,
        "beaif/portada.html",
        "BLANDSKRON Enterprise AI Framework",
        c.DESCRIPCION,
        (),
        _otro(lang).RUTA,
        pilares=c.PILARES,
        independencia=c.INDEPENDENCIA,
        principios_openai=c.PRINCIPIOS_OPENAI,
        pasos=c.PASOS,
        principios=c.PRINCIPIOS_BEAIF,
        totales=c.TOTALES,
    )


@require_safe
def pilar(request: HttpRequest, slug: str, lang: str = "es") -> HttpResponse:
    c = IDIOMAS[lang]
    actual = c.pilar_por_slug(slug)
    if actual is None:
        raise Http404("Pilar inexistente")
    indice = c.PILARES.index(actual)
    plantillas, registros = c.relacionados(actual)
    return _render(
        request,
        lang,
        "beaif/pilar.html",
        f"{c.TEXTOS['pilar']} {actual.numero} · {actual.titulo}",
        actual.proposito,
        ((actual.titulo, actual.url),),
        _otro(lang).PILARES[indice].url,
        pilar=actual,
        plantillas=plantillas,
        registros=registros,
        anterior=c.PILARES[indice - 1] if indice > 0 else None,
        siguiente=c.PILARES[indice + 1] if indice + 1 < len(c.PILARES) else None,
    )


def _seccion(request: HttpRequest, lang: str, clave: str, plantilla: str, **extra: Any) -> HttpResponse:
    c = IDIOMAS[lang]
    otro = _otro(lang)
    titulo, descripcion = c.PAGINAS[clave]
    ruta = c.RUTA + c.SECCIONES[clave]
    return _render(
        request,
        lang,
        plantilla,
        titulo,
        descripcion,
        ((titulo, ruta),),
        otro.RUTA + otro.SECCIONES[clave],
        **extra,
    )


@require_safe
def plantillas(request: HttpRequest, lang: str = "es") -> HttpResponse:
    c = IDIOMAS[lang]
    return _seccion(
        request,
        lang,
        "plantillas",
        "beaif/catalogo.html",
        elementos=c.PLANTILLAS,
        etapas=c.ETAPAS,
        entrada=c.ENTRADAS["plantillas"],
    )


@require_safe
def registros(request: HttpRequest, lang: str = "es") -> HttpResponse:
    c = IDIOMAS[lang]
    return _seccion(
        request,
        lang,
        "registros",
        "beaif/catalogo.html",
        elementos=c.REGISTROS,
        etapas=c.ETAPAS,
        entrada=c.ENTRADAS["registros"],
    )


@require_safe
def ciclo(request: HttpRequest, lang: str = "es") -> HttpResponse:
    c = IDIOMAS[lang]
    return _seccion(
        request, lang, "ciclo", "beaif/ciclo.html", pasos=c.PASOS, etapas=c.ETAPAS, pilares=c.PILARES
    )


@require_safe
def estructura(request: HttpRequest, lang: str = "es") -> HttpResponse:
    return _seccion(request, lang, "estructura", "beaif/estructura.html", secciones=IDIOMAS[lang].ESTRUCTURA)


@require_safe
def referencias(request: HttpRequest, lang: str = "es") -> HttpResponse:
    return _seccion(
        request, lang, "referencias", "beaif/referencias.html", referencias=IDIOMAS[lang].REFERENCIAS
    )
