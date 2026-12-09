"""Formulario público de contacto comercial con protecciones anti-spam."""

import re
from typing import Any

from django import forms
from django.conf import settings
from django.utils import timezone

from apps.contacto.models import Lead
from apps.contacto.services import (
    NECESIDADES_SELECCIONABLES,
    generar_marca_tiempo,
    normalizar_origen_interno,
    validar_marca_tiempo,
)

NECESIDAD_CHIP_CHOICES = tuple((clave, Lead.Necesidad(clave).label) for clave in NECESIDADES_SELECCIONABLES)
CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]")


class ContactoForm(forms.ModelForm):
    necesidad = forms.ChoiceField(
        label="¿Qué te interesa?",
        choices=NECESIDAD_CHIP_CHOICES,
        initial=Lead.Necesidad.AGENTES_IA,
        widget=forms.RadioSelect,
    )
    consentimiento = forms.BooleanField(
        label=(
            "Acepto que BLANDSKRON SpA use estos datos para responder mi solicitud, "
            "según su política de privacidad."
        ),
        required=True,
        error_messages={
            "required": "Debes aceptar la política de privacidad para enviar tu solicitud.",
        },
    )
    sitio_web = forms.CharField(
        label="Sitio web (no completar)",
        required=False,
        widget=forms.TextInput(
            attrs={
                "tabindex": "-1",
                "autocomplete": "off",
            }
        ),
    )
    marca_tiempo = forms.CharField(
        required=False,
        widget=forms.HiddenInput,
    )
    origen = forms.CharField(
        required=False,
        widget=forms.HiddenInput,
    )

    class Meta:
        model = Lead
        fields = ("nombre", "correo", "empresa", "cargo", "telefono", "necesidad", "mensaje")
        widgets = {
            "nombre": forms.TextInput(attrs={"autocomplete": "name"}),
            "correo": forms.EmailInput(attrs={"autocomplete": "email"}),
            "empresa": forms.TextInput(attrs={"autocomplete": "organization"}),
            "cargo": forms.TextInput(attrs={"autocomplete": "organization-title"}),
            "telefono": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "mensaje": forms.Textarea(attrs={"rows": 4, "maxlength": 4000}),
        }
        help_texts = {
            "telefono": "Opcional. Formato +56 9 1234 5678.",
        }
        error_messages = {
            "nombre": {"required": "Ingresa tu nombre y apellido."},
            "correo": {
                "required": "Ingresa tu correo corporativo.",
                "invalid": "Ingresa un correo corporativo válido.",
            },
            "mensaje": {"required": "Describe brevemente tu desafío (mínimo 10 caracteres)."},
        }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        origen_inicial = kwargs.pop("origen_inicial", "/contacto/")
        necesidad_inicial = kwargs.pop("necesidad_inicial", Lead.Necesidad.AGENTES_IA)
        super().__init__(*args, **kwargs)
        if not self.is_bound:
            self.initial.setdefault("necesidad", necesidad_inicial)
            self.initial.setdefault("origen", origen_inicial)
            self.initial.setdefault("marca_tiempo", generar_marca_tiempo())

    def _limpiar_linea(self, campo: str) -> str:
        valor = (self.cleaned_data.get(campo) or "").strip()
        if CONTROL_CHARS_RE.search(valor):
            raise forms.ValidationError(
                "Este campo no puede contener saltos de línea ni caracteres de control."
            )
        return valor

    def clean_nombre(self) -> str:
        return self._limpiar_linea("nombre")

    def clean_empresa(self) -> str:
        return self._limpiar_linea("empresa")

    def clean_cargo(self) -> str:
        return self._limpiar_linea("cargo")

    def clean(self) -> dict[str, Any]:
        cleaned_data = super().clean()
        # Si el campo trampa viene lleno, la vista responderá como éxito silencioso sin guardar.
        if (cleaned_data.get("sitio_web") or "").strip():
            return cleaned_data

        token = (cleaned_data.get("marca_tiempo") or "").strip()
        if not validar_marca_tiempo(token):
            raise forms.ValidationError(
                "Por seguridad, espera al menos 3 segundos antes de enviar el formulario "
                "e inténtalo de nuevo."
            )
        return cleaned_data

    def guardar_lead(self, *, origen_defecto: str = "/contacto/") -> Lead:
        lead: Lead = self.save(commit=False)
        lead.nombre = lead.nombre.strip()
        lead.correo = lead.correo.strip().lower()
        lead.empresa = lead.empresa.strip()
        lead.cargo = lead.cargo.strip()
        lead.telefono = lead.telefono.strip()
        lead.mensaje = lead.mensaje.strip()
        lead.origen = normalizar_origen_interno(
            self.cleaned_data.get("origen", ""),
            fallback=origen_defecto,
        )
        lead.consentimiento_en = timezone.now()
        lead.version_politica = settings.POLITICA_PRIVACIDAD_VERSION
        lead.save()
        return lead
