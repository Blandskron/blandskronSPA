"""Validación de formato E.164 para BLANDSKRON_WHATSAPP en el arranque."""

import re

from django.core.exceptions import ImproperlyConfigured

WHATSAPP_E164_RE = re.compile(r"^\+[1-9]\d{7,14}$")


def validar_whatsapp_configurado(valor: str) -> str:
    limpio = (valor or "").strip()
    if limpio and not WHATSAPP_E164_RE.fullmatch(limpio):
        raise ImproperlyConfigured(
            "BLANDSKRON_WHATSAPP debe tener formato E.164 (+ seguido de 8 a 15 dígitos) o quedar vacío."
        )
    return limpio
