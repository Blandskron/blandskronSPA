"""Genera las guías descargables en PDF con los tokens y las fuentes del sitio.

Uso desde web/: python guias/generar.py
Requiere Chromium de Playwright (requirements-dev.txt). Los PDF se versionan en static/guias/.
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


def generar() -> int:
    motor = Engine(dirs=[FUENTES, WEB / "templates"])
    SALIDA.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        navegador = p.chromium.launch()
        for guia in GUIAS:
            contenido = (FUENTES / f"{guia['archivo']}.html").read_text(encoding="utf-8")
            hojas = [h.strip() for h in contenido.split(SEPARADOR_HOJA) if h.strip()]
            html = motor.get_template("base.html").render(Context({"guia": guia, "hojas": hojas}))
            # El HTML temporal vive junto a las fuentes para resolver las rutas relativas.
            temporal = FUENTES / f".{guia['archivo']}.tmp.html"
            temporal.write_text(html, encoding="utf-8")
            try:
                pagina = navegador.new_page(viewport={"width": 794, "height": 1123})
                pagina.emulate_media(media="print")
                pagina.goto(temporal.as_uri(), wait_until="networkidle")
                pagina.evaluate("document.fonts.ready.then(() => true)")
                errores += [f"{guia['archivo']}, {d}" for d in pagina.evaluate(DESBORDES)]
                pagina.pdf(
                    path=SALIDA / f"{guia['archivo']}.pdf",
                    prefer_css_page_size=True,
                    print_background=True,
                    tagged=True,
                    outline=True,
                )
                pagina.close()
            finally:
                temporal.unlink(missing_ok=True)
        navegador.close()
    for error in errores:
        print(f"Contenido desbordado en {error}", file=sys.stderr)
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(generar())
