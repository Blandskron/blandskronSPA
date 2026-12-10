"""Middleware de cabeceras de seguridad, CSP estricta, IP cliente y protección de login."""

import hashlib
import hmac
from collections.abc import Callable
from urllib.parse import urlsplit

from django.conf import settings
from django.core.cache import cache
from django.http import HttpRequest, HttpResponse, HttpResponsePermanentRedirect

CSP_DIRECTIVES_BASE = (
    "default-src 'self'; "
    "base-uri 'self'; "
    "form-action 'self'; "
    "object-src 'none'; "
    "frame-ancestors 'none'; "
    "img-src 'self' data:; "
    "font-src 'self'; "
    "style-src 'self'; "
    "script-src 'self'; "
    "connect-src 'self'"
)

PERMISSIONS_POLICY = "camera=(), microphone=(), geolocation=(), interest-cohort=()"

ADMIN_LOGIN_MAX_ATTEMPTS_DEFAULT = 5
ADMIN_LOGIN_WINDOW_SECONDS_DEFAULT = 900


def obtener_ip_cliente(request: HttpRequest) -> str:
    """Extrae la IP cliente respetando cabeceras de proxy solo si está habilitado."""
    if getattr(settings, "TRUST_PROXY_IP_HEADERS", False):
        cf_ip = (request.META.get("HTTP_CF_CONNECTING_IP") or "").strip()
        if cf_ip:
            return cf_ip
        xff = (request.META.get("HTTP_X_FORWARDED_FOR") or "").strip()
        if xff:
            primer_salto = xff.split(",")[0].strip()
            if primer_salto:
                return primer_salto
    return (request.META.get("REMOTE_ADDR") or "0.0.0.0").strip()


def hash_ip_cliente(request: HttpRequest) -> str:
    """Calcula un HMAC-SHA256 de la IP cliente sin almacenarla en texto claro."""
    ip = obtener_ip_cliente(request)
    clave = settings.SECRET_KEY.encode("utf-8")
    return hmac.new(clave, ip.encode("utf-8"), hashlib.sha256).hexdigest()


class AdminLoginRateLimitMiddleware:
    """Limita intentos fallidos de inicio de sesión en el panel de administración por IP."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        login_path = f"/{settings.DJANGO_ADMIN_PATH}/login/"
        if request.method != "POST" or request.path != login_path:
            return self.get_response(request)

        max_intentos = int(getattr(settings, "ADMIN_LOGIN_MAX_ATTEMPTS", ADMIN_LOGIN_MAX_ATTEMPTS_DEFAULT))
        ventana = int(getattr(settings, "ADMIN_LOGIN_WINDOW_SECONDS", ADMIN_LOGIN_WINDOW_SECONDS_DEFAULT))
        cache_key = f"admin:login:fail:{hash_ip_cliente(request)}"

        fallos = int(cache.get(cache_key, 0))
        if fallos >= max_intentos:
            resp = HttpResponse(
                "Demasiados intentos fallidos de inicio de sesión. Intenta nuevamente en unos minutos.",
                status=429,
                content_type="text/plain; charset=utf-8",
            )
            resp["Retry-After"] = str(ventana)
            return resp

        response = self.get_response(request)
        user = getattr(request, "user", None)
        autenticado = bool(user and getattr(user, "is_authenticated", False))
        if response.status_code == 302 and autenticado:
            cache.delete(cache_key)
        else:
            if fallos == 0:
                cache.set(cache_key, 1, timeout=ventana)
            else:
                try:
                    cache.incr(cache_key)
                except ValueError:
                    cache.set(cache_key, fallos + 1, timeout=ventana)
        return response


class CanonicalHostMiddleware:
    """Redirige permanentemente (301) www.<dominio> hacia el host canónico de SITE_URL (BSK-061)."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        host = request.get_host().split(":")[0].lower()
        canonical = urlsplit(settings.SITE_URL)
        canonical_host = (canonical.hostname or "").lower()
        if canonical_host and host == f"www.{canonical_host}":
            destino = f"{settings.SITE_URL.rstrip('/')}{request.get_full_path()}"
            return HttpResponsePermanentRedirect(destino)
        return self.get_response(request)


class SecurityHeadersMiddleware:
    """Aplica CSP estricta sin unsafe-inline ni terceros y cabeceras de aislamiento."""

    def __init__(self, get_response: Callable[[HttpRequest], HttpResponse]) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        response = self.get_response(request)
        policy = CSP_DIRECTIVES_BASE
        if not settings.DEBUG or request.is_secure() or settings.SECURE_SSL_REDIRECT:
            policy = f"{policy}; upgrade-insecure-requests"
        response.setdefault("Content-Security-Policy", policy)
        response.setdefault("Permissions-Policy", PERMISSIONS_POLICY)
        response.setdefault("Cross-Origin-Opener-Policy", "same-origin")
        admin_prefix = f"/{settings.DJANGO_ADMIN_PATH}"
        if request.path == admin_prefix or request.path.startswith(f"{admin_prefix}/"):
            response.setdefault("X-Robots-Tag", "noindex, nofollow")
        return response
