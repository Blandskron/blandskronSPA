"""Envío de correos transaccionales de confirmación y notificación interna (BSK-057).

Cada correo se envía de forma independiente: un fallo SMTP en uno no impide el otro
y nunca se propaga a la vista, porque el `Lead` ya quedó guardado antes del envío.
"""

import logging
import re
from dataclasses import dataclass
from email import policy
from email.utils import make_msgid, parseaddr
from functools import cache
from pathlib import Path

from django.conf import settings
from django.core.mail import EmailMultiAlternatives, get_connection
from django.core.mail.backends.base import BaseEmailBackend
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone

from apps.contacto.models import Lead
from config.context_processors import COMUNA, DIRECCION, formatear_whatsapp_legible

logger = logging.getLogger(__name__)

RAZON_SOCIAL = "BLANDSKRON SpA"
TELEFONO_COMERCIAL = "+56956460650"
LINKEDIN_EMPRESA = "https://www.linkedin.com/company/blandskron/"


@cache
def _colores_correo() -> dict[str, str]:
    """Resolver los primitivos de marca sin depender de CSS externo en el buzón."""
    try:
        css = (settings.BASE_DIR / "static/css/tokens.css").read_text(encoding="utf-8")
    except OSError:
        logger.exception("No se pudo cargar la paleta del acuse comercial")
        return {}
    return {
        nombre.replace("-", "_"): valor
        for nombre, valor in re.findall(r"--([a-z0-9-]+):\s*(#[a-fA-F0-9]{6});", css)
    }


class AcuseComercial(EmailMultiAlternatives):
    """Agrupa las imágenes con el HTML y mantiene el texto plano independiente."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.imagenes = {nombre: make_msgid(domain="blandskron.cl")[1:-1] for nombre in ("logo", "separador")}

    def message(self, *, policy=policy.default):
        mensaje = super().message(policy=policy)
        html = mensaje.get_body(preferencelist=("html",))
        for nombre, cid in self.imagenes.items():
            png = Path(__file__).parent / "assets" / f"{nombre}.png"
            html.add_related(
                png.read_bytes(), maintype="image", subtype="png", cid=f"<{cid}>", disposition="inline"
            )
        return mensaje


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
        "direccion": f"{DIRECCION}, {COMUNA}, Chile",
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
    respuesta = settings.CONTACT_NOTIFY_EMAIL
    if parseaddr(respuesta)[1].casefold() == parseaddr(settings.DEFAULT_FROM_EMAIL)[1].casefold():
        respuesta = settings.CONTACT_EMAIL_PUBLIC
    contexto = {
        "nombre": lead.nombre,
        "interes_legible": lead.get_necesidad_display(),
        "razon_social": RAZON_SOCIAL,
        "sitio_url": settings.SITE_URL,
        "correo_publico": settings.CONTACT_EMAIL_PUBLIC,
        "telefono": TELEFONO_COMERCIAL,
        "telefono_legible": formatear_whatsapp_legible(TELEFONO_COMERCIAL),
        "linkedin": LINKEDIN_EMPRESA,
        "color": _colores_correo(),
    }
    correo = AcuseComercial(
        subject=f"{settings.EMAIL_SUBJECT_PREFIX}Recibimos tu solicitud | Coordinemos una reunión",
        body=render_to_string("emails/acuse.txt", contexto),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[lead.correo],
        reply_to=[respuesta],
        connection=connection,
    )
    correo.attach_alternative(
        render_to_string("emails/acuse.html", contexto | {"cid": correo.imagenes}), "text/html"
    )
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
