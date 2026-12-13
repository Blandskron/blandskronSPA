"""Sincronización explícita. El sitio sirve una instantánea sin depender de GitHub."""

import json
import logging
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).parent
logger = logging.getLogger(__name__)


def load_releases(slug, repo):
    """Ante un fallo de la instantánea, conservar el enlace oficial a GitHub."""
    base = f"https://github.com/{repo}/releases/"
    try:
        rows = json.loads((ROOT / f"{slug}.json").read_text(encoding="utf-8"))
        if not isinstance(rows, list):
            raise ValueError("Se esperaba una lista de versiones")
        for row in rows:
            date.fromisoformat(row["date"])
            if not row["tag"] or not row["url"].startswith(base + "tag/"):
                raise ValueError("Versión inválida")
            for name, url in row["assets"]:
                if not name or not url.startswith(base + "download/"):
                    raise ValueError("Artefacto inválido")
        return rows
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        logger.exception("No se pudo cargar la instantánea de %s", slug)
        return None


def published(repo, releases):
    base = f"https://github.com/{repo}/releases/"
    for item in releases:
        if item["draft"] or item["prerelease"] or not item["published_at"]:
            continue
        if not item["html_url"].startswith(base + "tag/"):
            raise ValueError("URL de versión inesperada")
        assets = [
            (asset["name"], asset["browser_download_url"])
            for asset in item["assets"]
            if asset["state"] == "uploaded"
            and asset["size"] > 0
            and asset["browser_download_url"].startswith(base + "download/")
        ]
        yield dict(tag=item["tag_name"], date=item["published_at"][:10], url=item["html_url"], assets=assets)


def sync(slug, repo):
    rows = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{repo}/releases?per_page=100&page={page}"
        with urlopen(Request(url, headers={"Accept": "application/vnd.github+json"}), timeout=15) as response:
            batch = json.load(response)
        rows.extend(published(repo, batch))
        if len(batch) < 100:
            break
        page += 1
    rows.sort(key=lambda r: r["date"], reverse=True)
    path = ROOT / f"{slug}.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


if __name__ == "__main__":
    from .catalog import PRODUCTS

    for slug, product in PRODUCTS.items():
        sync(slug, product["repo"])
