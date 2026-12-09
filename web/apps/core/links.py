"""Clasificación segura de enlaces internos y externos para blandskron.cl."""

from urllib.parse import urlsplit

SITE_HOSTS = {"blandskron.cl", "www.blandskron.cl"}


def es_url_externa(url: str, current_host: str = "") -> bool:
    """Devuelve True si `url` apunta por HTTP(S) o ruta relativa de protocolo a un host externo."""
    if not url:
        return False
    try:
        # Los navegadores normalizan barras invertidas como barras en navegación HTTP(S).
        value = str(url).strip().replace("\\", "/")
        if value.startswith("//"):
            value = "//" + value.lstrip("/")
        else:
            scheme, separator, authority = value.partition("://")
            if separator and scheme.lower() in {"http", "https"}:
                value = f"{scheme}://{authority.lstrip('/')}"
        parsed = urlsplit(value)
        if parsed.scheme.lower() not in {"", "http", "https"} or not parsed.hostname:
            return False
        host = parsed.hostname.lower().rstrip(".")
        local = (urlsplit(f"//{current_host}").hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    return host not in SITE_HOSTS and host != local


is_external_web_url = es_url_externa
