"""Servicios de seguridad, anti-spam y normalización para el formulario de contacto."""

import hashlib
import hmac
import time

from django.conf import settings
from django.core import signing
from django.core.cache import cache
from django.http import HttpRequest
from django.utils.http import url_has_allowed_host_and_scheme

from apps.contacto.models import Lead

TIMESTAMP_SALT = "bsk-cl-contacto-ts"
MIN_FORM_SECONDS = 3.0
MAX_FORM_AGE_SECONDS = 86400
RATE_LIMIT_MAX_SUBMISSIONS = 5
RATE_LIMIT_WINDOW_SECONDS = 3600

# Claves visibles como chips en el formulario (05-contenido §4); `otro` queda solo para el admin.
NECESIDADES_SELECCIONABLES: tuple[str, ...] = (
    Lead.Necesidad.AGENTES_IA,
    Lead.Necesidad.RAG,
    Lead.Necesidad.AUTOMATIZACION,
    Lead.Necesidad.SOFTWARE,
    Lead.Necesidad.DATOS,
    Lead.Necesidad.CIBERSEGURIDAD,
    Lead.Necesidad.SERVICIOS_TI,
    Lead.Necesidad.CONSULTORIA,
)

SLUG_A_NECESIDAD: dict[str, str] = {
    "ia-generativa-y-agentes": Lead.Necesidad.AGENTES_IA,
    "rag-y-conocimiento-corporativo": Lead.Necesidad.RAG,
    "automatizacion-inteligente": Lead.Necesidad.AUTOMATIZACION,
    "ingenieria-de-software": Lead.Necesidad.SOFTWARE,
    "datos-y-analitica": Lead.Necesidad.DATOS,
    "ciberseguridad-y-gobierno-de-ia": Lead.Necesidad.CIBERSEGURIDAD,
    "cloud-y-devops": Lead.Necesidad.SERVICIOS_TI,
    "consultoria-y-formacion": Lead.Necesidad.CONSULTORIA,
}


def generar_marca_tiempo(*, desfase_segundos: float = 0.0) -> str:
    """Genera una marca temporal firmada (permite desfase positivo en pruebas)."""
    ts = time.time() - desfase_segundos
    return signing.dumps({"ts": ts}, salt=TIMESTAMP_SALT)


def validar_marca_tiempo(
    token: str,
    *,
    min_segundos: float = MIN_FORM_SECONDS,
    max_edad_segundos: int = MAX_FORM_AGE_SECONDS,
) -> bool:
    """Verifica firma, vigencia y que hayan transcurrido al menos `min_segundos`."""
    if not token:
        return False
    try:
        payload = signing.loads(token, salt=TIMESTAMP_SALT, max_age=max_edad_segundos)
        emitido_en = float(payload["ts"])
    except (signing.BadSignature, signing.SignatureExpired, KeyError, TypeError, ValueError):
        return False
    transcurrido = time.time() - emitido_en
    return min_segundos <= transcurrido <= max_edad_segundos


def hash_ip_cliente(request: HttpRequest) -> str:
    """Calcula un HMAC-SHA256 de la IP remota sin almacenarla en texto claro."""
    ip = (request.META.get("REMOTE_ADDR") or "0.0.0.0").strip()
    clave = settings.SECRET_KEY.encode("utf-8")
    return hmac.new(clave, ip.encode("utf-8"), hashlib.sha256).hexdigest()


def consumir_cuota_envio_ip(
    request: HttpRequest,
    *,
    limite: int = RATE_LIMIT_MAX_SUBMISSIONS,
    ventana_segundos: int = RATE_LIMIT_WINDOW_SECONDS,
) -> bool:
    """Devuelve True si la IP aún dispone de cuota en la hora actual e incrementa el contador."""
    cache_key = f"contacto:rl:{hash_ip_cliente(request)}"
    actual = int(cache.get(cache_key, 0))
    if actual >= limite:
        return False
    if actual == 0:
        cache.set(cache_key, 1, timeout=ventana_segundos)
    else:
        try:
            cache.incr(cache_key)
        except ValueError:
            cache.set(cache_key, actual + 1, timeout=ventana_segundos)
    return True


def normalizar_origen_interno(valor: str, fallback: str = "/contacto/") -> str:
    """Acepta únicamente rutas internas seguras que comiencen con una sola barra `/`."""
    limpio = (valor or "").strip()
    if (
        limpio
        and limpio.startswith("/")
        and not limpio.startswith("//")
        and "\\" not in limpio
        and url_has_allowed_host_and_scheme(limpio, allowed_hosts=None)
    ):
        return limpio[:200]
    return fallback


def resolver_necesidad_preseleccionada(valor: str) -> str:
    """Resuelve `?necesidad=` desde clave de modelo o desde slug de solución."""
    limpio = (valor or "").strip().lower()
    if limpio in NECESIDADES_SELECCIONABLES:
        return limpio
    if limpio in SLUG_A_NECESIDAD:
        return SLUG_A_NECESIDAD[limpio]
    return Lead.Necesidad.AGENTES_IA
