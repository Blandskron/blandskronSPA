"""Vistas públicas del formulario de contacto y confirmación PRG (BSK-056)."""

from typing import Any

from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from apps.contacto.emails import enviar_correos_contacto
from apps.contacto.forms import ContactoForm
from apps.contacto.services import (
    consumir_cuota_envio_ip,
    generar_marca_tiempo,
    resolver_necesidad_preseleccionada,
)
from apps.core.seo import schema_pagina_interior

SESION_CORREO = "contacto_correo"
SESION_ENVIADO = "contacto_enviado"
ORIGEN_DEFECTO = "/contacto/"

PAGE_TITLE = "Contacto · Agenda una reunión | BLANDSKRON SpA"
PAGE_DESCRIPTION = (
    "Agenda una reunión comercial con BLANDSKRON SpA para evaluar proyectos "
    "de agentes de IA, RAG, automatización, software y servicios TI en Chile."
)
AVISO_FALLO_SMTP = (
    "Recibimos tu solicitud, pero no pudimos enviarte el correo de confirmación. "
    "Nuestro equipo te contactará igualmente."
)
ERROR_RATE_LIMIT = (
    "Has alcanzado el límite de 5 solicitudes por hora. "
    "Intenta nuevamente más tarde o escríbenos directamente por correo."
)


def _renderizar_formulario(request: HttpRequest, form: ContactoForm, *, status: int = 200) -> HttpResponse:
    contexto: dict[str, Any] = {
        "form": form,
        "page_title": PAGE_TITLE,
        "page_description": PAGE_DESCRIPTION,
        "structured_data": schema_pagina_interior((("Inicio", "/"), ("Contacto", "/contacto/"))),
    }
    return render(request, "contacto/contacto.html", contexto, status=status)


def _con_marca_tiempo_nueva(form: ContactoForm) -> ContactoForm:
    """Reconstruye el formulario con los datos enviados, sus errores y una marca temporal fresca.

    Así el reenvío tras corregir errores vuelve a exigir el mínimo de 3 s desde que se mostró.
    """
    datos = form.data.copy()
    datos["marca_tiempo"] = generar_marca_tiempo()
    regenerado = ContactoForm(datos)
    regenerado._errors = form.errors
    return regenerado


def _marcar_envio(request: HttpRequest, correo: str) -> None:
    request.session[SESION_ENVIADO] = True
    request.session[SESION_CORREO] = correo


@require_http_methods(["GET", "POST"])
def formulario(request: HttpRequest) -> HttpResponse:
    if request.method != "POST":
        necesidad = resolver_necesidad_preseleccionada(request.GET.get("necesidad", ""))
        form = ContactoForm(origen_inicial=ORIGEN_DEFECTO, necesidad_inicial=necesidad)
        return _renderizar_formulario(request, form)

    # 1. Campo trampa: los bots reciben la misma redirección de éxito, sin Lead ni correos.
    if (request.POST.get("sitio_web") or "").strip():
        _marcar_envio(request, "")
        return redirect("contacto:gracias")

    # 2. Validación de campos, consentimiento y marca temporal firmada (>= 3 s).
    form = ContactoForm(request.POST)
    if not form.is_valid():
        return _renderizar_formulario(request, _con_marca_tiempo_nueva(form))

    # 3. Límite de 5 envíos válidos por hora por hash de IP (sin IP en claro).
    if not consumir_cuota_envio_ip(request):
        form.add_error(None, ERROR_RATE_LIMIT)
        return _renderizar_formulario(request, _con_marca_tiempo_nueva(form), status=429)

    # 4. El lead se guarda antes de tocar el SMTP: un fallo de correo nunca lo pierde.
    lead = form.guardar_lead(origen_defecto=ORIGEN_DEFECTO)
    resultado = enviar_correos_contacto(lead)
    if not resultado.acuse_enviado:
        messages.warning(request, AVISO_FALLO_SMTP)

    _marcar_envio(request, lead.correo)
    return redirect("contacto:gracias")


@require_http_methods(["GET"])
def gracias(request: HttpRequest) -> HttpResponse:
    if not request.session.get(SESION_ENVIADO):
        return redirect("contacto:formulario")
    return render(
        request,
        "contacto/gracias.html",
        {
            "page_title": "Solicitud recibida | BLANDSKRON SpA",
            "page_description": "Confirmación de recepción de solicitud comercial en BLANDSKRON SpA.",
            "robots_directive": "noindex, nofollow",
            "correo_confirmacion": request.session.get(SESION_CORREO, ""),
        },
    )
