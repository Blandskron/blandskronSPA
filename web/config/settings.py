"""Configuración Django para blandskron.cl (BLANDSKRON SpA)."""

import os
import re
import secrets
import sys
from pathlib import Path
from urllib.parse import urlsplit

from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

from config.whatsapp import validar_whatsapp_configurado

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


IS_TESTING = (
    "test" in sys.argv
    or "pytest" in sys.modules
    or "PYTEST_CURRENT_TEST" in os.environ
    or any("pytest" in arg for arg in sys.argv)
)

DEBUG = _env_bool("DJANGO_DEBUG", default=False)

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "").strip()
if not SECRET_KEY:
    if DEBUG or IS_TESTING:
        SECRET_KEY = secrets.token_urlsafe(50)
    else:
        raise ImproperlyConfigured("DJANGO_SECRET_KEY debe configurarse cuando DJANGO_DEBUG es false.")

ALLOWED_HOSTS = [h.strip() for h in os.getenv("DJANGO_ALLOWED_HOSTS", "").split(",") if h.strip()]
if not DEBUG and not ALLOWED_HOSTS and not IS_TESTING:
    raise ImproperlyConfigured("DJANGO_ALLOWED_HOSTS debe configurarse cuando DJANGO_DEBUG es false.")

CSRF_TRUSTED_ORIGINS = [
    origin.strip() for origin in os.getenv("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if origin.strip()
]

DJANGO_ADMIN_PATH = os.getenv("DJANGO_ADMIN_PATH", "panel-bsk").strip().strip("/")
if not re.fullmatch(r"[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*", DJANGO_ADMIN_PATH):
    raise ImproperlyConfigured("DJANGO_ADMIN_PATH debe ser una ruta relativa válida.")
_RESERVED_ADMIN_PREFIXES = {
    "admin",
    "servicios",
    "tecnologia-propia",
    "casos",
    "empresa",
    "contacto",
    "privacidad",
    "terminos",
    "accesibilidad",
    "static",
    "_cota",
}
if DJANGO_ADMIN_PATH.split("/")[0].lower() in _RESERVED_ADMIN_PREFIXES:
    raise ImproperlyConfigured("DJANGO_ADMIN_PATH no puede ser 'admin' ni coincidir con una ruta pública.")

SITE_URL = os.getenv("SITE_URL", "https://blandskron.cl").strip().rstrip("/") or "https://blandskron.cl"
_parsed_site_url = urlsplit(SITE_URL)
if _parsed_site_url.scheme not in {"http", "https"} or not _parsed_site_url.netloc:
    raise ImproperlyConfigured("SITE_URL debe ser una URL absoluta válida (ej. https://blandskron.cl).")
if (_parsed_site_url.hostname or "").lower().startswith("www."):
    raise ImproperlyConfigured("SITE_URL no debe usar el subdominio 'www'.")

SITE_NOINDEX = _env_bool("SITE_NOINDEX", default=False)

CONTACT_EMAIL_PUBLIC = os.getenv("CONTACT_EMAIL_PUBLIC", "contacto@blandskron.com").strip()

BLANDSKRON_WHATSAPP = validar_whatsapp_configurado(os.getenv("BLANDSKRON_WHATSAPP", ""))

POLITICA_PRIVACIDAD_VERSION = os.getenv("POLITICA_PRIVACIDAD_VERSION", "2026-12").strip() or "2026-12"

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "apps.core",
    "apps.servicios",
    "apps.casos",
    "apps.contacto",
    "apps.beaif",
]

MIDDLEWARE = [
    "config.security.CanonicalHostMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "config.security.SecurityHeadersMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "config.security.AdminLoginRateLimitMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "config.context_processors.sitio",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

_db_path_raw = os.getenv("DJANGO_DB_PATH", "").strip() or "db.sqlite3"
_db_path = Path(_db_path_raw)
if not _db_path.is_absolute():
    _db_path = BASE_DIR / _db_path

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": str(_db_path),
        "OPTIONS": {
            "timeout": 20,
            "transaction_mode": "IMMEDIATE",
            "init_command": ("PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL; PRAGMA busy_timeout=5000;"),
        },
    }
}

_cache_dir_raw = os.getenv("DJANGO_CACHE_DIR", "").strip()
_cache_dir = Path(_cache_dir_raw) if _cache_dir_raw else (BASE_DIR / ".cache")
if not _cache_dir.is_absolute():
    _cache_dir = BASE_DIR / _cache_dir

CACHES = {
    "default": (
        {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
            "LOCATION": "blandskron-cl",
        }
        if IS_TESTING
        else {
            "BACKEND": "django.core.cache.backends.filebased.FileBasedCache",
            "LOCATION": str(_cache_dir),
            "OPTIONS": {"MAX_ENTRIES": 1000},
        }
    )
}

TRUST_PROXY_IP_HEADERS = _env_bool("DJANGO_TRUST_PROXY_IP_HEADERS", default=False)
ADMIN_LOGIN_MAX_ATTEMPTS = int(os.getenv("DJANGO_ADMIN_LOGIN_MAX_ATTEMPTS", "5"))
ADMIN_LOGIN_WINDOW_SECONDS = int(os.getenv("DJANGO_ADMIN_LOGIN_WINDOW_SECONDS", "900"))

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "es-cl"
TIME_ZONE = "America/Santiago"
USE_I18N = True
USE_TZ = True

PREPEND_WWW = False
APPEND_SLASH = True

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
WHITENOISE_MAX_AGE = 31536000

STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if IS_TESTING
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        ),
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

SECURE_SSL_REDIRECT = _env_bool("DJANGO_SECURE_SSL_REDIRECT", default=True) and not DEBUG and not IS_TESTING
SECURE_PROXY_SSL_HEADER = (
    ("HTTP_X_FORWARDED_PROTO", "https")
    if _env_bool("DJANGO_USE_PROXY_SSL_HEADER", default=True) and not DEBUG
    else None
)
SECURE_HSTS_SECONDS = 31536000 if SECURE_SSL_REDIRECT else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = SECURE_SSL_REDIRECT
# Nota BSK-021 (security.W021): HSTS preload permanece en False hasta que el dueño apruebe
# registrar blandskron.cl de forma permanente en la lista HSTS preload de los navegadores.
SECURE_HSTS_PRELOAD = False
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"
SESSION_COOKIE_SECURE = not DEBUG and not IS_TESTING
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SECURE = not DEBUG and not IS_TESTING
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SAMESITE = "Lax"
X_FRAME_OPTIONS = "DENY"

EMAIL_BACKEND = os.getenv("EMAIL_BACKEND", "django.core.mail.backends.smtp.EmailBackend").strip()
EMAIL_HOST = os.getenv("EMAIL_HOST", "mail.blandskron.com").strip()
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "465"))
if EMAIL_PORT == 465:
    EMAIL_USE_SSL = True
    EMAIL_USE_TLS = False
else:
    EMAIL_USE_SSL = _env_bool("EMAIL_USE_SSL", default=False)
    EMAIL_USE_TLS = _env_bool("EMAIL_USE_TLS", default=True)

EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "noreply@blandskron.com").strip()
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "")
DEFAULT_FROM_EMAIL = os.getenv(
    "DEFAULT_FROM_EMAIL",
    "BLANDSKRON SpA <noreply@blandskron.com>",
).strip()
SERVER_EMAIL = DEFAULT_FROM_EMAIL
EMAIL_SUBJECT_PREFIX = os.getenv("EMAIL_SUBJECT_PREFIX", "[BLANDSKRON] ")
EMAIL_TIMEOUT = int(os.getenv("EMAIL_TIMEOUT", "10"))
CONTACT_NOTIFY_EMAIL = os.getenv("CONTACT_NOTIFY_EMAIL", "").strip() or DEFAULT_FROM_EMAIL

LOG_LEVEL = os.getenv("DJANGO_LOG_LEVEL", "INFO").strip().upper() or "INFO"
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "estandar": {
            "format": "[{asctime}] {levelname} {name}: {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "estandar",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "WARNING",
    },
    "loggers": {
        "apps": {
            "handlers": ["console"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "config": {
            "handlers": ["console"],
            "level": LOG_LEVEL,
            "propagate": False,
        },
        "django.request": {
            "handlers": ["console"],
            "level": "ERROR",
            "propagate": False,
        },
        "django.security": {
            "handlers": ["console"],
            "level": "WARNING",
            "propagate": False,
        },
    },
}
