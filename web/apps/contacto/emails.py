"""Envío de correos transaccionales de confirmación y notificación interna (BSK-057).

Cada correo se envía de forma independiente: un fallo SMTP en uno no impide el otro
y nunca se propaga a la vista, porque el `Lead` ya quedó guardado antes del envío.
"""

import logging
from dataclasses import dataclass

from django.conf import settings
from django.core.mail import EmailMultiAlternatives, get_connection
from django.core.mail.backends.base import BaseEmailBackend
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone

from apps.contacto.models import Lead

logger = logging.getLogger(__name__)

RAZON_SOCIAL = "BLANDSKRON SpA"


@dataclass(frozen=True)
class ResultadoEnvio:
    acuse_enviado: bool
    notificacion_enviada: bool

    @property
    def completo(self) -> bool:
        return self.acuse_enviado and self.notificacion_enviada


def _linea_segura(texto: str) -> str:
    """Evita inyección de cabeceras: un asunto nunca puede contener saltos de línea."""
    return " ".join((texto or "").split())


def construir_url_admin_lead(lead: Lead) -> str:
    ruta = reverse("admin:contacto_lead_change", args=[lead.pk])
    return f"{settings.SITE_URL}{ruta}"


def _contexto(lead: Lead) -> dict[str, object]:
    return {
        "lead": lead,
        "interes_legible": lead.get_necesidad_display(),
        "razon_social": RAZON_SOCIAL,
        "sitio_url": settings.SITE_URL,
        "correo_publico": settings.CONTACT_EMAIL_PUBLIC,
        "admin_url": construir_url_admin_lead(lead),
        "creado_local": timezone.localtime(lead.creado_en).strftime("%d-%m-%Y %H:%M"),
    }


def construir_acuse(
    lead: Lead,
    *,
    connection: BaseEmailBackend | None = None,
) -> EmailMultiAlternatives:
    contexto = _contexto(lead)
    correo = EmailMultiAlternatives(
        subject=f"{settings.EMAIL_SUBJECT_PREFIX}Recibimos tu solicitud",
        body=render_to_string("emails/acuse.txt", contexto),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[lead.correo],
        reply_to=[settings.CONTACT_NOTIFY_EMAIL],
        connection=connection,
    )
    correo.attach_alternative(render_to_string("emails/acuse.html", contexto), "text/html")
    return correo


def construir_notificacion(
    lead: Lead,
    *,
    connection: BaseEmailBackend | None = None,
) -> EmailMultiAlternatives:
    contexto = _contexto(lead)
    empresa = f" ({lead.empresa})" if lead.empresa else ""
    asunto = _linea_segura(f"Nueva solicitud comercial: {lead.nombre}{empresa}")
    return EmailMultiAlternatives(
        subject=f"{settings.EMAIL_SUBJECT_PREFIX}{asunto}",
        body=render_to_string("emails/notificacion.txt", contexto),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.CONTACT_NOTIFY_EMAIL],
        reply_to=[lead.correo],
        connection=connection,
    )


def _enviar(correo: EmailMultiAlternatives, *, tipo: str, lead: Lead) -> bool:
    try:
        correo.send(fail_silently=False)
    except Exception:
        # Cualquier fallo (SMTP, red, timeout, plantilla) se registra sin perder el lead.
        logger.exception("Fallo al enviar el correo de %s del lead id=%s", tipo, lead.pk)
        return False
    return True


def enviar_correos_contacto(lead: Lead) -> ResultadoEnvio:
    """Envía primero la notificación interna y luego el acuse reutilizando una sola conexión SMTP."""
    connection = get_connection(fail_silently=False)
    try:
        connection.open()
    except Exception:
        logger.exception("Fallo al abrir conexión SMTP para el lead id=%s", lead.pk)
        return ResultadoEnvio(acuse_enviado=False, notificacion_enviada=False)

    try:
        notificacion_ok = _enviar(
            construir_notificacion(lead, connection=connection),
            tipo="notificación interna",
            lead=lead,
        )
        acuse_ok = _enviar(
            construir_acuse(lead, connection=connection),
            tipo="acuse",
            lead=lead,
        )
    finally:
        try:
            connection.close()
        except Exception:
            logger.exception("Fallo al cerrar conexión SMTP para el lead id=%s", lead.pk)
    return ResultadoEnvio(acuse_enviado=acuse_ok, notificacion_enviada=notificacion_ok)
