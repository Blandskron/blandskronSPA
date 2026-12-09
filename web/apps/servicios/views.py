"""Vistas públicas de servicios y tecnología propia (BSK-045, BSK-060)."""

from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

from apps.core.seo import schema_detalle_servicio, schema_pagina_interior
from apps.servicios.content import (
    CICLO_VIDA_IA,
    MODELOS_SERVICIO,
    PLATAFORMAS_PROPIAS,
    SERVICIOS,
    SERVICIOS_POR_SLUG,
)


def indice(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "servicios/indice.html",
        {
            "servicios": SERVICIOS,
            "modelos": MODELOS_SERVICIO,
            "page_title": "Soluciones de IA, automatización y servicios TI | BLANDSKRON SpA",
            "page_description": (
                "Ocho líneas de solución de BLANDSKRON SpA: agentes de IA, RAG, automatización, "
                "software, datos, ciberseguridad, cloud y consultoría para empresas en Chile."
            ),
            "seccion_activa": "servicios",
            "structured_data": schema_pagina_interior((("Inicio", "/"), ("Soluciones", "/servicios/"))),
        },
    )


def detalle(request: HttpRequest, slug: str) -> HttpResponse:
    servicio = SERVICIOS_POR_SLUG.get(slug)
    if servicio is None:
        raise Http404("Solución no encontrada.")
    otros = tuple(s for s in SERVICIOS if s.slug != slug)
    return render(
        request,
        "servicios/detalle.html",
        {
            "servicio": servicio,
            "etapas": CICLO_VIDA_IA,
            "otros_servicios": otros,
            "page_title": servicio.titulo_seo,
            "page_description": servicio.descripcion_seo,
            "seccion_activa": "servicios",
            "structured_data": schema_detalle_servicio(servicio),
        },
    )


def tecnologia(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "servicios/tecnologia.html",
        {
            "plataformas": PLATAFORMAS_PROPIAS,
            "page_title": "Blandskron Lab · Plataformas propias | BLANDSKRON SpA",
            "page_description": (
                "Agnara y el ecosistema Kron: frameworks y plataformas de código abierto que "
                "desarrolla el laboratorio de BLANDSKRON SpA."
            ),
            "seccion_activa": "tecnologia",
            "structured_data": schema_pagina_interior(
                (("Inicio", "/"), ("Tecnología propia", "/tecnologia-propia/"))
            ),
        },
    )
