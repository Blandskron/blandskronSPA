"""Generadores de datos estructurados JSON-LD (Schema.org) para blandskron.cl (BSK-060)."""

from collections.abc import Sequence
from typing import Any

from django.conf import settings

from apps.servicios.content import SERVICIOS, Pregunta, Servicio
from config.context_processors import COMUNA, DIRECCION

SCHEMA_CONTEXT = "https://schema.org"


def _url_absoluta(ruta: str) -> str:
    if ruta.startswith(("http://", "https://")):
        return ruta
    base = settings.SITE_URL.rstrip("/")
    sufijo = ruta if ruta.startswith("/") else f"/{ruta}"
    return f"{base}{sufijo}"


def schema_organizacion() -> dict[str, Any]:
    base = settings.SITE_URL.rstrip("/")
    return {
        "@type": "Organization",
        "@id": f"{base}/#organizacion",
        "name": "Blandskron",
        "legalName": "BLANDSKRON SpA",
        "url": f"{base}/",
        "logo": f"{base}/static/brand/logo-square.png",
        "email": settings.CONTACT_EMAIL_PUBLIC,
        "description": (
            "BLANDSKRON SpA diseña, construye y opera agentes de IA, soluciones RAG, "
            "automatización inteligente y servicios TI para empresas en Chile."
        ),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": DIRECCION,
            "addressLocality": COMUNA,
            "addressCountry": "CL",
        },
        "sameAs": [
            "https://blandskron.com/",
            "https://github.com/Blandskron",
        ],
    }


def schema_sitio() -> dict[str, Any]:
    base = settings.SITE_URL.rstrip("/")
    return {
        "@type": "WebSite",
        "@id": f"{base}/#sitio",
        "url": f"{base}/",
        "name": "Blandskron",
        "inLanguage": "es-CL",
        "publisher": {"@id": f"{base}/#organizacion"},
    }


def schema_servicio(servicio: Servicio) -> dict[str, Any]:
    base = settings.SITE_URL.rstrip("/")
    url = _url_absoluta(servicio.url)
    return {
        "@type": "Service",
        "@id": f"{url}#servicio",
        "name": servicio.nombre,
        "serviceType": servicio.nombre,
        "description": servicio.resumen,
        "url": url,
        "areaServed": {"@type": "Country", "name": "Chile"},
        "provider": {"@id": f"{base}/#organizacion"},
    }


def schema_faq(preguntas: Sequence[Pregunta]) -> dict[str, Any]:
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item.pregunta,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": item.respuesta,
                },
            }
            for item in preguntas
        ],
    }


def schema_breadcrumbs(migas: Sequence[tuple[str, str]]) -> dict[str, Any]:
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx,
                "name": nombre,
                "item": _url_absoluta(ruta),
            }
            for idx, (nombre, ruta) in enumerate(migas, start=1)
        ],
    }


def schema_portada() -> dict[str, Any]:
    graph: list[dict[str, Any]] = [schema_organizacion(), schema_sitio()]
    graph.extend(schema_servicio(s) for s in SERVICIOS)
    return {
        "@context": SCHEMA_CONTEXT,
        "@graph": graph,
    }


def schema_detalle_servicio(servicio: Servicio) -> dict[str, Any]:
    migas = (
        ("Inicio", "/"),
        ("Soluciones", "/servicios/"),
        (servicio.nombre, servicio.url),
    )
    graph: list[dict[str, Any]] = [
        schema_organizacion(),
        schema_breadcrumbs(migas),
        schema_servicio(servicio),
    ]
    if servicio.preguntas:
        graph.append(schema_faq(servicio.preguntas))
    return {
        "@context": SCHEMA_CONTEXT,
        "@graph": graph,
    }


def schema_pagina_interior(migas: Sequence[tuple[str, str]]) -> dict[str, Any]:
    return {
        "@context": SCHEMA_CONTEXT,
        "@graph": [
            schema_organizacion(),
            schema_breadcrumbs(migas),
        ],
    }
