"""Línea base técnica de SEO-E1-002 contra un sitio publicado.

Uso desde `web/` (solo biblioteca estándar; Lighthouse se invoca con `npx`):

    .venv\\Scripts\\python.exe scripts/linea_base.py inventario --salida <dir>
    .venv\\Scripts\\python.exe scripts/linea_base.py ttfb --salida <dir>
    .venv\\Scripts\\python.exe scripts/linea_base.py lighthouse --salida <dir> [--ejecuciones 3]
    .venv\\Scripts\\python.exe scripts/linea_base.py resumen --salida <dir>

Cada orden escribe JSON en `<dir>`; `resumen` imprime tablas Markdown con la mediana y el rango.
Solo hace solicitudes GET de lectura y respeta una pausa entre solicitudes.
"""

from __future__ import annotations

import argparse
import http.client
import json
import shutil
import statistics
import subprocess
import time
from collections import deque
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

BASE = "https://blandskron.cl"
USER_AGENT = "linea-base-seo/1.0"
PAUSA = 0.3
INTENTOS = 4
EXTENSIONES_ESTATICAS = (
    ".pdf",
    ".docx",
    ".xlsx",
    ".png",
    ".jpg",
    ".svg",
    ".webp",
    ".zip",
    ".msi",
    ".css",
    ".js",
)

PLANTILLAS: dict[str, str] = {
    "Portada": "/",
    "Servicios": "/servicios/",
    "Detalle de servicio": "/servicios/ingenieria-de-software/",
    "Tecnología propia": "/tecnologia-propia/",
    "Empresa": "/empresa/",
    "Cultura": "/cultura/",
    "Contacto": "/contacto/",
    "Legal": "/privacidad/",
    "KronCode": "/kroncode",
    "KronFlow": "/kronflow",
    "BEAIF portada": "/beaif/",
    "BEAIF pilar": "/beaif/pilares/estrategia-y-liderazgo/",
    "BEAIF catálogo": "/beaif/plantillas/",
}


class _Pagina(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.enlaces: list[str] = []
        self.canonical = ""
        self.robots = ""
        self.titulo = ""
        self.h1: list[str] = []
        self._en: str | None = None
        self._buffer: list[str] = []

    def handle_starttag(self, tag, attrs):
        datos = {k: v or "" for k, v in attrs}
        if tag == "a" and datos.get("href"):
            self.enlaces.append(datos["href"])
        elif tag == "link" and datos.get("rel") == "canonical":
            self.canonical = datos.get("href", "")
        elif tag == "meta" and datos.get("name") == "robots":
            self.robots = datos.get("content", "")
        elif tag in ("title", "h1"):
            self._en, self._buffer = tag, []

    def handle_endtag(self, tag):
        if tag == self._en:
            texto = " ".join("".join(self._buffer).split())
            if tag == "title":
                self.titulo = texto
            else:
                self.h1.append(texto)
            self._en = None

    def handle_data(self, data):
        if self._en:
            self._buffer.append(data)


def _get(url: str) -> dict:
    """GET sin seguir redirecciones. Devuelve estado, cabeceras, cuerpo, TTFB y tiempo total en ms."""
    partes = urlsplit(url)
    conexion_cls = http.client.HTTPSConnection if partes.scheme == "https" else http.client.HTTPConnection
    conexion = conexion_cls(partes.netloc, timeout=30)
    ruta = partes.path or "/"
    if partes.query:
        ruta += "?" + partes.query
    inicio = time.perf_counter()
    conexion.request("GET", ruta, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"})
    respuesta = conexion.getresponse()
    ttfb = (time.perf_counter() - inicio) * 1000
    cuerpo = respuesta.read()
    total = (time.perf_counter() - inicio) * 1000
    conexion.close()
    return {
        "estado": respuesta.status,
        "cabeceras": {k.lower(): v for k, v in respuesta.getheaders()},
        "cuerpo": cuerpo,
        "ttfb_ms": round(ttfb, 1),
        "total_ms": round(total, 1),
    }


def _normalizar(base_url: str, href: str) -> str | None:
    absoluta = urljoin(base_url, href.strip())
    partes = urlsplit(absoluta)
    if partes.scheme not in ("http", "https") or partes.netloc != urlsplit(BASE).netloc:
        return None
    if partes.path.lower().endswith(EXTENSIONES_ESTATICAS) or partes.path.startswith("/static/"):
        return None
    return f"{BASE}{partes.path or '/'}"


def _rutas_sitemap() -> list[str]:
    cuerpo = _get(BASE + "/sitemap.xml")["cuerpo"].decode("utf-8")
    return [trozo.split("</loc>")[0].strip() for trozo in cuerpo.split("<loc>")[1:]]


def inventario(salida: Path) -> None:
    """Rastreo en anchura desde la portada: estado, canonical, título, H1, profundidad y enlaces entrantes."""
    paginas: dict[str, dict] = {}
    entrantes: dict[str, set[str]] = {}
    cola = deque([(BASE + "/", 0)])
    vistos = {BASE + "/"}
    while cola:
        url, profundidad = cola.popleft()
        resp = _get(url)
        time.sleep(PAUSA)
        fila = {
            "url": url,
            "estado": resp["estado"],
            "profundidad": profundidad,
            "ttfb_ms": resp["ttfb_ms"],
            "bytes_html": len(resp["cuerpo"]),
        }
        if resp["estado"] in (301, 302, 307, 308):
            fila["destino"] = resp["cabeceras"].get("location", "")
            destino = _normalizar(url, fila["destino"])
            if destino and destino not in vistos:
                vistos.add(destino)
                cola.append((destino, profundidad))
        elif resp["estado"] == 200 and "text/html" in resp["cabeceras"].get("content-type", ""):
            parser = _Pagina()
            parser.feed(resp["cuerpo"].decode("utf-8", "replace"))
            fila.update(canonical=parser.canonical, titulo=parser.titulo, h1=parser.h1, robots=parser.robots)
            for href in parser.enlaces:
                destino = _normalizar(url, href)
                if not destino or destino == url:
                    continue
                entrantes.setdefault(destino, set()).add(url)
                if destino not in vistos:
                    vistos.add(destino)
                    cola.append((destino, profundidad + 1))
        paginas[url] = fila
    sitemap = _rutas_sitemap()
    for url, fila in paginas.items():
        fila["enlaces_entrantes"] = len(entrantes.get(url, ()))
        fila["en_sitemap"] = url in sitemap
    resultado = {
        "fecha": datetime.now().astimezone().isoformat(timespec="seconds"),
        "paginas": list(paginas.values()),
        "sitemap_no_alcanzadas": sorted(set(sitemap) - set(paginas)),
    }
    _escribir(salida / "inventario.json", resultado)
    print(f"{len(paginas)} URL rastreadas; {len(resultado['sitemap_no_alcanzadas'])} del sitemap sin enlace")


def ttfb(salida: Path, repeticiones: int = 5) -> None:
    """Primera solicitud de la sesión y mediana de las siguientes por plantilla."""
    filas = []
    for nombre, ruta in PLANTILLAS.items():
        medidas = []
        for _ in range(repeticiones + 1):
            medidas.append(_get(BASE + ruta))
            time.sleep(PAUSA)
        calientes = [m["ttfb_ms"] for m in medidas[1:]]
        filas.append(
            {
                "plantilla": nombre,
                "ruta": ruta,
                "primera_ms": medidas[0]["ttfb_ms"],
                "caliente_mediana_ms": statistics.median(calientes),
                "caliente_min_ms": min(calientes),
                "caliente_max_ms": max(calientes),
                "bytes_html": len(medidas[0]["cuerpo"]),
            }
        )
    http_plano = _get(BASE.replace("https://", "http://") + "/")
    resultado = {
        "fecha": datetime.now().astimezone().isoformat(timespec="seconds"),
        "plantillas": filas,
        "http": {
            "estado": http_plano["estado"],
            "location": http_plano["cabeceras"].get("location", ""),
            "hsts_https": _get(BASE + "/")["cabeceras"].get("strict-transport-security", ""),
        },
    }
    _escribir(salida / "ttfb.json", resultado)
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


def lighthouse(salida: Path, ejecuciones: int) -> None:
    """Lighthouse móvil y escritorio por plantilla. Guarda cada JSON completo en `<salida>/lighthouse/`."""
    npx = shutil.which("npx")
    if not npx:
        raise SystemExit("npx no está disponible")
    carpeta = salida / "lighthouse"
    carpeta.mkdir(parents=True, exist_ok=True)
    version = subprocess.run([npx, "--no-install", "lighthouse", "--version"], capture_output=True, text=True)
    (carpeta / "version.txt").write_text(version.stdout.strip(), encoding="utf-8")
    for nombre, ruta in PLANTILLAS.items():
        for dispositivo in ("movil", "escritorio"):
            for n in range(1, ejecuciones + 1):
                destino = carpeta / f"{_slug(nombre)}-{dispositivo}-{n}.json"
                for intento in range(1, INTENTOS + 1):
                    if destino.exists():
                        if _valido(destino):
                            break
                        # Un error de Lighthouse no es una medición: se archiva y se repite.
                        destino.rename(destino.with_suffix(f".error-{intento}.json.txt"))
                    _ejecutar_lighthouse(npx, BASE + ruta, destino, dispositivo)
                print(f"{nombre} · {dispositivo} · {n}", flush=True)


def _valido(informe: Path) -> bool:
    datos = json.loads(informe.read_text(encoding="utf-8"))
    return not datos.get("runtimeError") and all(c["score"] is not None for c in datos["categories"].values())


def _ejecutar_lighthouse(npx: str, url: str, destino: Path, dispositivo: str) -> None:
    comando = [
        npx,
        "--no-install",
        "lighthouse",
        url,
        "--output=json",
        f"--output-path={destino}",
        "--quiet",
        "--only-categories=performance,accessibility,best-practices,seo",
        "--chrome-flags=--headless=new",
    ]
    if dispositivo == "escritorio":
        comando.append("--preset=desktop")
    subprocess.run(comando, check=False)


def _metricas(informe: dict) -> dict:
    auditorias = informe["audits"]

    def valor(clave: str) -> float | None:
        return auditorias.get(clave, {}).get("numericValue")

    return {
        **{cat: round(informe["categories"][cat]["score"] * 100) for cat in informe["categories"]},
        "fcp_ms": valor("first-contentful-paint"),
        "lcp_ms": valor("largest-contentful-paint"),
        "cls": valor("cumulative-layout-shift"),
        "tbt_ms": valor("total-blocking-time"),
        "ttfb_ms": valor("server-response-time"),
        "peso_kb": (valor("total-byte-weight") or 0) / 1024,
        "hora": informe["fetchTime"],
    }


def resumen(salida: Path) -> None:
    """Imprime tablas Markdown con mediana y rango por plantilla y escribe `resumen.json`."""
    carpeta = salida / "lighthouse"
    version = (carpeta / "version.txt").read_text(encoding="utf-8").strip()
    claves = ("performance", "accessibility", "best-practices", "seo")
    claves += ("lcp_ms", "cls", "tbt_ms", "ttfb_ms", "peso_kb")
    datos: dict[str, dict] = {}
    for dispositivo in ("movil", "escritorio"):
        print(f"\n### {dispositivo.capitalize()} (Lighthouse {version})\n")
        print("| Plantilla | Rend. | Acc. | BP | SEO | LCP (s) | CLS | TBT (ms) | TTFB (ms) | KB | Err. |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for nombre in PLANTILLAS:
            informes = [
                p for p in sorted(carpeta.glob(f"{_slug(nombre)}-{dispositivo}-*.json")) if _valido(p)
            ]
            metricas = [_metricas(json.loads(p.read_text(encoding="utf-8"))) for p in informes]
            if not metricas:
                continue
            errores = len(list(carpeta.glob(f"{_slug(nombre)}-{dispositivo}-*.error-*.json.txt")))
            fila = {"ejecuciones_validas": len(metricas), "errores_de_lighthouse": errores}
            for clave in claves:
                valores = [m[clave] for m in metricas if m.get(clave) is not None]
                fila[clave] = {
                    "mediana": statistics.median(valores),
                    "min": min(valores),
                    "max": max(valores),
                    "n": len(valores),
                }
            fila["horas"] = [m["hora"] for m in metricas]
            datos.setdefault(dispositivo, {})[nombre] = fila
            celdas = [
                _celda(fila["performance"]),
                _celda(fila["accessibility"]),
                _celda(fila["best-practices"]),
                _celda(fila["seo"]),
                _celda(fila["lcp_ms"], escala=1000, decimales=2),
                _celda(fila["cls"], decimales=3),
                _celda(fila["tbt_ms"]),
                _celda(fila["ttfb_ms"]),
                _celda(fila["peso_kb"]),
            ]
            print(f"| {nombre} | " + " | ".join(celdas) + f" | {errores} |")
    _escribir(salida / "resumen.json", {"lighthouse": version, "plantillas": PLANTILLAS, "resultados": datos})


def _celda(estadistica: dict, escala: float = 1, decimales: int = 0) -> str:
    def fmt(valor: float) -> str:
        return f"{valor / escala:.{decimales}f}".replace(".", ",")

    mediana, minimo, maximo = (fmt(estadistica[k]) for k in ("mediana", "min", "max"))
    return mediana if minimo == maximo else f"{mediana} ({minimo}–{maximo})"


def _slug(nombre: str) -> str:
    traduccion = str.maketrans("áéíóú ", "aeiou-")
    return nombre.lower().translate(traduccion)


def _escribir(ruta: Path, datos: dict) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("orden", choices=("inventario", "ttfb", "lighthouse", "resumen"))
    parser.add_argument("--salida", type=Path, required=True)
    parser.add_argument("--ejecuciones", type=int, default=3)
    args = parser.parse_args()
    if args.orden == "inventario":
        inventario(args.salida)
    elif args.orden == "ttfb":
        ttfb(args.salida)
    elif args.orden == "lighthouse":
        lighthouse(args.salida, args.ejecuciones)
    else:
        resumen(args.salida)


if __name__ == "__main__":
    main()
