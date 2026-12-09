"""Filtros y etiquetas de plantilla para enlaces de blandskron.cl."""

from typing import Any

from django import template
from django.utils.html import format_html

from apps.core.links import es_url_externa

register = template.Library()


@register.filter(name="es_externo")
def es_externo(url: Any, current_host: str = "") -> bool:
    """Devuelve True cuando la URL pertenece a un dominio externo a blandskron.cl."""
    if not url:
        return False
    return es_url_externa(str(url), current_host=str(current_host or ""))


@register.simple_tag(takes_context=True)
def atributos_enlace_externo(context: dict[str, Any], url: Any) -> str:
    """Devuelve `rel="noopener noreferrer"` (y `target="_blank"`) si la URL es externa."""
    request = context.get("request")
    host = request.get_host() if request is not None else ""
    if url and es_url_externa(str(url), current_host=host):
        return format_html('target="{}" rel="{}"', "_blank", "noopener noreferrer")
    return ""
