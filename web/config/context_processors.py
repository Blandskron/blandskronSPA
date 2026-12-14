"""Context processor global con metadatos de BLANDSKRON SpA para todas las plantillas."""

from typing import Any
from urllib.parse import quote

from django.conf import settings
from django.http import HttpRequest
from django.utils import timezone
from django.utils.functional import SimpleLazyObject

# Domicilio comercial confirmado por la empresa (decisión del 13-12-2026).
DIRECCION = "Morandé 835, piso 11, oficina 1107"
COMUNA = "Santiago"

# Página de empresa en LinkedIn. Vacía hasta que la empresa confirme la URL (D-E1-08); con
# valor vacío no se muestra el enlace.
LINKEDIN_EMPRESA_URL = ""

WHATSAPP_DEFAULT_MESSAGE = "Hola, quiero agendar una reunión con Blandskron."


def construir_whatsapp_url(numero: str, mensaje: str = WHATSAPP_DEFAULT_MESSAGE) -> str:
    limpio = (numero or "").strip()
    if not limpio:
        return ""
    digitos = limpio.lstrip("+")
    return f"https://wa.me/{digitos}?text={quote(mensaje)}"


def formatear_whatsapp_legible(numero: str) -> str:
    limpio = (numero or "").strip()
    if limpio.startswith("+569") and len(limpio) == 12:
        return f"+56 9 {limpio[4:8]} {limpio[8:]}"
    return limpio


def _casos_visibles() -> bool:
    from django.db import DatabaseError

    from apps.casos.models import casos_visibles

    try:
        return casos_visibles()
    except (DatabaseError, AssertionError):
        return False


def sitio(request: HttpRequest) -> dict[str, Any]:
    whatsapp_raw = getattr(settings, "BLANDSKRON_WHATSAPP", "")
    path = request.path if request is not None else "/"
    return {
        "SITIO": {
            "nombre": "Blandskron",
            "razon_social": "BLANDSKRON SpA",
            "url": settings.SITE_URL,
            "correo": settings.CONTACT_EMAIL_PUBLIC,
            "whatsapp": whatsapp_raw,
            "whatsapp_legible": formatear_whatsapp_legible(whatsapp_raw),
            "whatsapp_url": construir_whatsapp_url(whatsapp_raw),
            "anio": timezone.localdate().year,
            "ciudad": "Santiago, Chile",
            "direccion": DIRECCION,
            "direccion_completa": f"{DIRECCION}, {COMUNA}, Chile",
            "fundador_nombre": "Bastián Landskron",
            "fundador_url": "https://blandskron.com/",
            "credenciales_url": "https://blandskron.com/credenciales/",
            "blog_url": "https://blandskron.com/blog/",
            "linkedin_url": LINKEDIN_EMPRESA_URL,
        },
        "default_canonical_url": f"{settings.SITE_URL}{path}",
        "site_noindex": settings.SITE_NOINDEX,
        "es_portada": path == "/",
        # Evaluación diferida: solo consulta la BD si la plantilla usa la variable (D-03).
        "casos_visibles": SimpleLazyObject(_casos_visibles),
    }
