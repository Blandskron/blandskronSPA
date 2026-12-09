"""Etiqueta segura para emitir bloques JSON-LD en <head> sin riesgo XSS."""

import json
from typing import Any

from django import template
from django.utils.html import format_html
from django.utils.safestring import SafeString, mark_safe

register = template.Library()

_JSON_ESCAPES = {
    ord(">"): "\\u003E",
    ord("<"): "\\u003C",
    ord("&"): "\\u0026",
}


@register.simple_tag
def json_ld(data: dict[str, Any] | None) -> SafeString:
    if not data:
        return mark_safe("")
    serializado = json.dumps(data, ensure_ascii=False, separators=(",", ":")).translate(_JSON_ESCAPES)
    return format_html('<script type="application/ld+json">{}</script>', mark_safe(serializado))
