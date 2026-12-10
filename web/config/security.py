"""Middleware de cabeceras de seguridad, CSP estricta y host canónico sin www."""

from collections.abc import Callable
from urllib.parse import urlsplit

from django.conf import settings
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
