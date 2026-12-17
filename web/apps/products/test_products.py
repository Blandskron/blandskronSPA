import json
from io import BytesIO
from urllib.error import URLError

import pytest

from . import releases
from .catalog import pages
from .releases import published


@pytest.mark.django_db
def test_public_catalog(client, settings):
    settings.SITE_NOINDEX = False
    suffixes = ("", "/privacy", "/terms", "/support", "/download", "/docs", "/security", "/changelog")
    expected = {prefix + "kroncode" + suffix for prefix in ("", "en/") for suffix in suffixes}
    assert {path for path, params in pages() if params["slug"] == "kroncode"} == expected
    sitemap = client.get("/sitemap.xml", secure=True).content.decode()
    robots = client.get("/robots.txt", secure=True).content.decode()
    assert "Sitemap:" in robots and "Disallow: /kroncode" not in robots
    for route, _ in pages():
        url = "/" + route
        assert settings.SITE_URL + url + "</loc>" in sitemap
        response = client.get(url, secure=True)
        assert response.status_code == 200
        assert "script-src 'self'" in response["Content-Security-Policy"]
        html = response.content.decode()
        assert 'hreflang="en"' in html and 'hreflang="es"' in html
        assert 'content="index, follow"' in html
        assert "application/ld+json" in html
        assert client.head(url, secure=True).status_code == 200


@pytest.mark.django_db
def test_release_fallback(client, monkeypatch, tmp_path):
    monkeypatch.setattr(releases, "ROOT", tmp_path)
    snapshot = tmp_path / "kroncode.json"
    for payload in (None, "{", '[{"date":"2026-01-01","tag":"v1","url":"https://example.org/"}]'):
        if payload is not None:
            snapshot.write_text(payload, encoding="utf-8")
        for path in ("/kroncode/download", "/kroncode/changelog"):
            response = client.get(path, secure=True)
            assert response.status_code == 200
            assert "No pudimos cargar" in response.content.decode()
            assert b"https://github.com/Blandskron/KronCode/releases" in response.content
            assert b"https://example.org/" not in response.content


@pytest.mark.django_db
def test_release_sync_and_outage(client, monkeypatch, tmp_path):
    monkeypatch.setattr(releases, "ROOT", tmp_path)
    repo = "Blandskron/KronCode"
    base = f"https://github.com/{repo}/releases/"
    artifact = base + "download/v1/demo.zip"
    item = dict(
        draft=False,
        prerelease=False,
        tag_name="v1",
        html_url=base + "tag/v1",
        published_at="2026-01-01T15:00:00Z",
        assets=[dict(state="uploaded", name="demo.zip", size=1, browser_download_url=artifact)],
    )
    monkeypatch.setattr(releases, "urlopen", lambda *a, **kw: BytesIO(json.dumps([item]).encode()))
    releases.sync("kroncode", repo)

    def offline(*args, **kwargs):
        raise URLError("offline")

    monkeypatch.setattr(releases, "urlopen", offline)
    with pytest.raises(URLError):
        releases.sync("kroncode", repo)
    assert artifact.encode() in client.get("/kroncode/download", secure=True).content
    history = client.get("/en/kroncode/changelog", secure=True).content
    assert (base + "tag/v1").encode() in history
    assert artifact.encode() not in history


def test_release_filter():
    repo = "Blandskron/KronCode"
    base = f"https://github.com/{repo}/releases/"
    asset = dict(state="uploaded", name="app", size=10, browser_download_url=base + "download/v1/app")
    release = dict(
        draft=False,
        prerelease=False,
        tag_name="v1",
        html_url=base + "tag/v1",
        published_at="2026-01-01T00:00:00Z",
        assets=[asset, dict(asset, size=0), dict(asset, browser_download_url="https://example.org/app")],
    )
    rows = list(published(repo, [dict(release, draft=True), dict(release, prerelease=True), release]))
    assert len(rows) == 1
    assert rows[0]["assets"] == [("app", base + "download/v1/app")]


@pytest.mark.django_db
def test_kronflow(client):
    suffixes = ("", "/privacy", "/terms", "/support", "/download", "/docs", "/security", "/changelog")
    expected = {prefix + "kronflow" + suffix for prefix in ("", "en/") for suffix in suffixes}
    assert {path for path, params in pages() if params["slug"] == "kronflow"} == expected
    home = client.get("/kronflow", secure=True).content.decode()
    assert "Smart conversations." in home and "kronflow/bandeja" in home
    assert 'href="/kronflow/download"' in home and "Apache-2.0" in home
    assert (
        "no tiene afiliación ni respaldo de Meta o WhatsApp"
        in client.get("/kronflow/terms", secure=True).content.decode()
    )
    descargas = client.get("/kronflow/download", secure=True).content.decode()
    assert "https://github.com/Blandskron/KronFlow/releases/tag/v2.0.0" in descargas
    for url in ("/", "/tecnologia-propia/"):
        html = client.get(url, secure=True).content.decode()
        assert 'href="/kronflow"' in html
        assert 'href="https://github.com/Blandskron/KronFlow"' not in html


@pytest.mark.django_db
def test_kronplan(client):
    suffixes = ("", "/privacy", "/terms", "/support", "/download", "/docs", "/security", "/changelog")
    expected = {prefix + "kronplan" + suffix for prefix in ("", "en/") for suffix in suffixes}
    assert {path for path, params in pages() if params["slug"] == "kronplan"} == expected
    home = client.get("/kronplan", secure=True).content.decode()
    assert "Voten en privado." in home and "kronplan/mesa" in home
    assert 'href="/kronplan/download"' in home and "MIT" in home
    assert "Vote in private." in client.get("/en/kronplan", secure=True).content.decode()
    assert "licencia MIT" in client.get("/kronplan/terms", secure=True).content.decode()
    descargas = client.get("/kronplan/download", secure=True).content.decode()
    assert "https://github.com/Blandskron/KronPlan/releases" in descargas
    for url in ("/", "/tecnologia-propia/"):
        html = client.get(url, secure=True).content.decode()
        assert 'href="https://github.com/Blandskron/KronPlan"' not in html
    assert 'href="/kronplan"' in client.get("/tecnologia-propia/", secure=True).content.decode()


@pytest.mark.django_db
def test_footer_aplicaciones(client):
    html = client.get("/", secure=True).content.decode()
    columna = html.split("<h2>Aplicaciones</h2>", 1)[1].split("</ul>", 1)[0]
    for slug in ("kroncode", "kronflow", "kronplan"):
        assert f'href="/{slug}"' in columna
