"""Genera las guías descargables en PDF con los tokens y las fuentes del sitio.

Uso desde web/: python guias/generar.py [guias|beaif]  (sin argumentos genera ambas colecciones)
Requiere Chromium de Playwright y python-docx (requirements-dev.txt).
Los PDF se versionan en static/guias/; los PDF y DOCX de BEAIF, en static/beaif/.
"""

import sys
from pathlib import Path

from django.template import Context, Engine
from playwright.sync_api import sync_playwright

FUENTES = Path(__file__).resolve().parent
WEB = FUENTES.parent
SALIDA = WEB / "static" / "guias"
SEPARADOR_HOJA = "<!-- hoja -->"

GUIAS = (
    {
        "archivo": "guia-agentes-ia-empresa",
        "numero": "01",
        "corto": "Agentes de IA",
        "titulo": "Agentes de IA en tu empresa",
        "bajada": "Qué son, qué beneficios aportan y dónde empezar a usarlos con control.",
        "necesidad": "agentes_ia",
        "cierre": "Conversemos sobre el primer agente que tiene sentido en tu operación.",
    },
    {
        "archivo": "guia-rag-conocimiento-interno",
        "numero": "02",
        "corto": "RAG y conocimiento interno",
        "titulo": "RAG: el conocimiento interno de tu organización",
        "bajada": "Qué es, cómo aprovecha tus documentos y cómo comprobar que responde bien.",
        "necesidad": "rag",
        "cierre": "Revisemos juntos qué conocimiento de tu organización conviene conectar primero.",
    },
    {
        "archivo": "guia-ia-en-tu-organizacion",
        "numero": "03",
        "corto": "IA en tu organización",
        "titulo": "Usar IA en tu organización y mantenerse al día",
        "bajada": "Claude, Codex, Gemini y Antigravity: qué aporta cada uno y cómo sostener el cambio.",
        "necesidad": "consultoria",
        "cierre": "Armemos un plan de adopción que tu equipo pueda sostener y actualizar.",
    },
)

# Devuelve las hojas cuyo contenido no cabe en el alto disponible o se sale por el costado.
DESBORDES = """() => [...document.querySelectorAll('.hoja')].flatMap((hoja, i) => {
  const cuerpo = hoja.querySelector('.cuerpo');
  const fondo = cuerpo.getBoundingClientRect().bottom;
  const ultimo = cuerpo.lastElementChild.getBoundingClientRect().bottom;
  const ancho = cuerpo.scrollWidth - cuerpo.clientWidth;
  const sobra = Math.round(Math.max(ultimo - fondo, ancho));
  return sobra > 1 ? [`hoja ${i + 1}: ${sobra}px`] : [];
})"""


def _pdf(navegador, html: str, nombre: str, salida: Path) -> list[str]:
    """Imprime `html` como PDF A4 y devuelve las hojas desbordadas."""
    # El HTML temporal vive junto a las fuentes para resolver las rutas relativas.
    temporal = FUENTES / f".{nombre}.tmp.html"
    temporal.write_text(html, encoding="utf-8")
    try:
        pagina = navegador.new_page(viewport={"width": 794, "height": 1123})
        pagina.emulate_media(media="print")
        pagina.goto(temporal.as_uri(), wait_until="networkidle")
        pagina.evaluate("document.fonts.ready.then(() => true)")
        errores = [f"{nombre}, {d}" for d in pagina.evaluate(DESBORDES)]
        pagina.pdf(
            path=salida,
            prefer_css_page_size=True,
            print_background=True,
            tagged=True,
            outline=True,
        )
        pagina.close()
    finally:
        temporal.unlink(missing_ok=True)
    return errores


def _hojas(contenido: str) -> list[str]:
    return [h.strip() for h in contenido.split(SEPARADOR_HOJA) if h.strip()]


def generar_guias(navegador, motor) -> list[str]:
    SALIDA.mkdir(parents=True, exist_ok=True)
    errores = []
    for guia in GUIAS:
        hojas = _hojas((FUENTES / f"{guia['archivo']}.html").read_text(encoding="utf-8"))
        html = motor.get_template("base.html").render(Context({"guia": guia, "hojas": hojas}))
        errores += _pdf(navegador, html, guia["archivo"], SALIDA / f"{guia['archivo']}.pdf")
    return errores


def generar_beaif(navegador, motor) -> list[str]:
    """Genera PDF y DOCX de cada documento BEAIF que tenga fuente en guias/beaif/<archivo>.html."""
    sys.path.insert(0, str(WEB))
    from django.conf import settings

    if not settings.configured:
        settings.configure(BASE_DIR=WEB, USE_I18N=False)
    from exportar_docx import exportar

    from apps.beaif import content as c

    salida = WEB / "static" / c.CARPETA_ESTATICA
    salida.mkdir(parents=True, exist_ok=True)
    pilar_de = {d.codigo: p for p in c.PILARES for d in p.documentos}
    errores = []
    for item in c.todos_los_descargables():
        fuente = FUENTES / "beaif" / f"{item.archivo_base}.html"
        if not fuente.is_file():
            continue
        pilar = pilar_de.get(item.codigo)
        tipo = "Guía" if item is c.GUIA else "Documento base"
        doc = {
            "codigo": item.codigo,
            "titulo": item.titulo,
            "corto": item.titulo if len(item.titulo) < 48 else item.codigo,
            "eyebrow": f"Pilar {pilar.numero} · {pilar.titulo}"
            if pilar
            else "BLANDSKRON Enterprise AI Framework",
            "bajada": getattr(item, "finalidad", "") or (pilar.proposito if pilar else ""),
            "tipo": tipo,
            "version": EDICION_BEAIF["version"],
            "edicion": EDICION_BEAIF["edicion"],
            "licencia": c.LICENCIA[0],
            "pie": (
                f"BEAIF · {tipo} {EDICION_BEAIF['version']} · Edición {EDICION_BEAIF['edicion']}",
                f"BLANDSKRON SpA · Licencia {c.LICENCIA[0]} ({c.LICENCIA[1]})",
                c.AVISO_INDEPENDENCIA,
            ),
        }
        contexto = {**{k: getattr(c, k) for k in dir(c) if k.isupper()}, "item": item, "doc": doc}
        hojas = _hojas(motor.from_string(fuente.read_text(encoding="utf-8")).render(Context(contexto)))
        if item is not c.GUIA:
            hojas.insert(0, motor.get_template("beaif/_adaptar.html").render(Context(contexto)).strip())
        html = motor.get_template("beaif/base.html").render(Context({"doc": doc, "hojas": hojas}))
        errores += _pdf(navegador, html, item.archivo_base, salida / f"{item.archivo_base}.pdf")
        exportar(doc, hojas, salida / f"{item.archivo_base}.docx", WEB / "static" / "css" / "tokens.css")
    return errores


COLECCIONES = {"guias": generar_guias, "beaif": generar_beaif}
EDICION_BEAIF = {"version": "1.0", "edicion": "diciembre 2026"}


def generar(colecciones: list[str]) -> int:
    motor = Engine(dirs=[FUENTES, WEB / "templates"])
    errores = []
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        for nombre in colecciones or list(COLECCIONES):
            errores += COLECCIONES[nombre](navegador, motor)
        navegador.close()
    for error in errores:
        print(f"Contenido desbordado en {error}", file=sys.stderr)
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(generar(sys.argv[1:]))
