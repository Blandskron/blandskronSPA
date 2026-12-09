"""Etiquetas de plantilla para renderizar BoundField accesibles sin widget_tweaks."""

from typing import Any

from django import template
from django.forms import BoundField
from django.utils.safestring import SafeString

register = template.Library()


@register.simple_tag
def widget_accesible(
    field: BoundField,
    *,
    disabled: bool = False,
    clase_extra: str = "",
) -> SafeString:
    """Renderiza el widget de `field` inyectando aria-invalid y aria-describedby."""
    attrs: dict[str, Any] = {}
    field_id = field.auto_id or f"id_{field.name}"
    described_by: list[str] = []

    if field.help_text:
        described_by.append(f"{field_id}-help")
    if field.errors:
        attrs["aria-invalid"] = "true"
        described_by.append(f"{field_id}-err")
    if described_by:
        attrs["aria-describedby"] = " ".join(described_by)
    if disabled:
        attrs["disabled"] = "disabled"
    if clase_extra:
        attrs["class"] = clase_extra
    return field.as_widget(attrs=attrs)
