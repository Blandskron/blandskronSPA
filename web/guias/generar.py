"""Genera las guías descargables en PDF con los tokens y las fuentes del sitio.

Uso desde web/: python guias/generar.py [guias|beaif] [AI-001 TPL-002 ...]
(sin argumentos genera ambas colecciones; con códigos, solo esos descargables de BEAIF)
Requiere Chromium de Playwright, python-docx y openpyxl (requirements-dev.txt).
Los PDF se versionan en static/guias/; los PDF, DOCX y XLSX de BEAIF, en static/beaif/.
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


def generar_beaif(navegador, motor, codigos: tuple[str, ...] = ()) -> list[str]:
    """Genera los descargables de BEAIF en static/beaif/.

    Documentos, plantillas y la guía: PDF y DOCX desde guias/beaif/<archivo>.html.
    Registros: XLSX desde las columnas de guias/registros_beaif.py.
    """
    sys.path.insert(0, str(WEB))
    from django.conf import settings

    if not settings.configured:
        settings.configure(BASE_DIR=WEB, USE_I18N=False)
    from exportar_docx import exportar
    from exportar_xlsx import exportar as exportar_xlsx
    from registros_beaif import REGISTROS

    from apps.beaif import content as c

    tokens = WEB / "static" / "css" / "tokens.css"
    salida = WEB / "static" / c.CARPETA_ESTATICA
    salida.mkdir(parents=True, exist_ok=True)
    pilar_de = {d.codigo: p for p in c.PILARES for d in p.documentos}
    etapa_de = {e.numero: e for e in c.ETAPAS}
    base = {k: getattr(c, k) for k in dir(c) if k.isupper()}
    base["catalogo"] = c.todos_los_descargables()
    errores = []
    for item in c.todos_los_descargables():
        if codigos and item.codigo not in codigos:
            continue
        fuente = FUENTES / "beaif" / f"{item.archivo_base}.html"
        es_registro = isinstance(item, c.Registro)
        if not (fuente.is_file() or (es_registro and item.codigo in REGISTROS)):
            continue
        pilar = pilar_de.get(item.codigo)
        etapa = etapa_de.get(getattr(item, "etapa", 0))
        if item is c.GUIA:
            tipo, eyebrow = "Guía", "BLANDSKRON Enterprise AI Framework"
        elif pilar:
            tipo, eyebrow = "Documento base", f"Pilar {pilar.numero} · {pilar.titulo}"
        else:
            tipo = "Registro" if es_registro else "Plantilla"
            eyebrow = f"{tipo} · Etapa {etapa.numero} · {etapa.titulo}"
        bajada = getattr(item, "finalidad", "") or (pilar.proposito if pilar else "")
        if es_registro:
            bajada = REGISTROS[item.codigo]["proposito"]
        elif isinstance(item, c.Plantilla) and item is not c.GUIA:
            bajada = f"{item.finalidad} Se completa por iniciativa y respalda una decisión del REG-009."
        elif isinstance(item, c.Documento):
            temas = [t[0].lower() + t[1:] if t[1:2].islower() else t for t in item.temas]
            bajada = "Aborda " + ", ".join(temas[:-1]) + " y " + temas[-1] + "."
        doc = {
            "codigo": item.codigo,
            "titulo": item.titulo,
            "corto": item.titulo if len(item.titulo) < 48 else item.codigo,
            "eyebrow": eyebrow,
            "bajada": bajada,
            "tipo": tipo,
            "version": EDICION_BEAIF["version"],
            "edicion": EDICION_BEAIF["edicion"],
            "licencia": c.LICENCIA[0],
            "ui": UI_BEAIF["es"],
            "pie": (
                f"BEAIF · {tipo} {EDICION_BEAIF['version']} · Edición {EDICION_BEAIF['edicion']}",
                f"BLANDSKRON SpA · Licencia {c.LICENCIA[0]} ({c.LICENCIA[1]})",
                c.AVISO_INDEPENDENCIA,
            ),
        }
        if es_registro:
            exportar_xlsx(doc, REGISTROS[item.codigo], salida / f"{item.archivo_base}.xlsx", tokens)
            continue
        contexto = Context({**base, "item": item, "doc": doc, "pilar": pilar, "etapa": etapa})
        hojas = _hojas(motor.from_string(fuente.read_text(encoding="utf-8")).render(contexto))
        if isinstance(item, c.Documento):
            hojas.insert(0, motor.get_template("beaif/_adaptar.html").render(contexto).strip())
        html = motor.get_template("beaif/base.html").render(Context({"doc": doc, "hojas": hojas}))
        errores += _pdf(navegador, html, item.archivo_base, salida / f"{item.archivo_base}.pdf")
        exportar(doc, hojas, salida / f"{item.archivo_base}.docx", tokens)
    if not codigos or c.GUIA.codigo in codigos:
        errores += _guia_en(navegador, motor, salida, tokens, exportar)
    return errores


def _guia_en(navegador, motor, salida: Path, tokens: Path, exportar) -> list[str]:
    """Guía 00 en inglés (D-06, opción b): mismo diseño con el contexto de content_en."""
    from apps.beaif import content_en as en

    item = en.GUIA
    fuente = FUENTES / "beaif" / f"{item.archivo_base}.html"
    edicion = EDICION_BEAIF["edicion_en"]
    doc = {
        "codigo": item.codigo,
        "titulo": item.titulo,
        "corto": item.titulo,
        "eyebrow": "BLANDSKRON Enterprise AI Framework",
        "bajada": item.finalidad,
        "tipo": "Guide",
        "version": EDICION_BEAIF["version"],
        "edicion": edicion,
        "licencia": en.LICENCIA[0],
        "ui": UI_BEAIF["en"],
        "pie": (
            f"BEAIF · Guide {EDICION_BEAIF['version']} · {edicion} edition",
            f"BLANDSKRON SpA · License {en.LICENCIA[0]} ({en.LICENCIA[1]})",
            en.AVISO_INDEPENDENCIA,
        ),
    }
    base = {k: getattr(en, k) for k in dir(en) if k.isupper()}
    contexto = Context({**base, "item": item, "doc": doc})
    hojas = _hojas(motor.from_string(fuente.read_text(encoding="utf-8")).render(contexto))
    html = motor.get_template("beaif/base.html").render(Context({"doc": doc, "hojas": hojas}))
    errores = _pdf(navegador, html, item.archivo_base, salida / f"{item.archivo_base}.pdf")
    exportar(doc, hojas, salida / f"{item.archivo_base}.docx", tokens)
    return errores


COLECCIONES = {"guias": generar_guias, "beaif": generar_beaif}
EDICION_BEAIF = {"version": "1.0", "edicion": "diciembre 2026", "edicion_en": "December 2026"}
UI_BEAIF = {
    "es": {
        "lang": "es-CL",
        "licencia": "Licencia",
        "edicion": "Edición",
        "banda_h2": "Te ayudamos a adaptarlo a tu organización.",
        "banda_p": (
            "La primera reunión dura 30 minutos. Revisamos tu punto de partida y te proponemos "
            "por dónde empezar."
        ),
        "banda_boton": "Agendar una reunión",
        "ruta": "/beaif/",
    },
    "en": {
        "lang": "en",
        "licencia": "License",
        "edicion": "Edition",
        "banda_h2": "We help you adapt it to your organization.",
        "banda_p": (
            "The first meeting takes 30 minutes. We review your starting point and suggest where to begin."
        ),
        "banda_boton": "Book a meeting",
        "ruta": "/en/beaif/",
        "palabras": "BEAIF, artificial intelligence, governance",
    },
}


def generar(colecciones: list[str]) -> int:
    motor = Engine(dirs=[FUENTES, WEB / "templates"])
    errores = []
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        nombres = [n for n in colecciones if n in COLECCIONES] or list(COLECCIONES)
        codigos = tuple(n for n in colecciones if n not in COLECCIONES)
        for nombre in nombres:
            if codigos and nombre == "beaif":
                errores += generar_beaif(navegador, motor, codigos)
            elif not codigos:
                errores += COLECCIONES[nombre](navegador, motor)
        navegador.close()
    for error in errores:
        print(f"Contenido desbordado en {error}", file=sys.stderr)
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(generar(sys.argv[1:]))
