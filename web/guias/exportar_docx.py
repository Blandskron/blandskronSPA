"""Exporta a DOCX editable las hojas HTML de un documento base de BEAIF.

Lee la misma fuente que el PDF y traduce las clases de las guías (entrada, tarjetas, tarjeta, nota,
lista, pasos, fuentes, campo, table) a estilos de Word. Los colores se leen por nombre desde
static/css/tokens.css para no duplicar valores hexadecimales.
"""

import re
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

TITULOS = "Manrope"
CUERPO = "Inter"


def leer_tokens(tokens_css: Path) -> dict[str, str]:
    texto = tokens_css.read_text(encoding="utf-8")
    return {m[1]: m[2][1:] for m in re.finditer(r"--([a-z0-9-]+):\s*(#[0-9A-Fa-f]{6})\s*;", texto)}


@dataclass
class Nodo:
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    hijos: list = field(default_factory=list)

    @property
    def clases(self) -> set[str]:
        return set(self.attrs.get("class", "").split())

    def texto(self) -> str:
        partes = [h if isinstance(h, str) else h.texto() for h in self.hijos]
        return re.sub(r"\s+", " ", "".join(partes)).strip()


class _Arbol(HTMLParser):
    VACIOS = {"br", "img", "hr"}

    def __init__(self) -> None:
        super().__init__()
        self.raiz = Nodo("raiz")
        self.pila = [self.raiz]

    def handle_starttag(self, tag, attrs):
        nodo = Nodo(tag, {k: v or "" for k, v in attrs})
        self.pila[-1].hijos.append(nodo)
        if tag not in self.VACIOS:
            self.pila.append(nodo)

    def handle_endtag(self, tag):
        for i in range(len(self.pila) - 1, 0, -1):
            if self.pila[i].tag == tag:
                del self.pila[i:]
                break

    def handle_data(self, data):
        self.pila[-1].hijos.append(data)


def _sombrear(celda_o_parrafo_pr, color: str) -> None:
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    celda_o_parrafo_pr.append(shd)


class Exportador:
    def __init__(self, tokens: dict[str, str]) -> None:
        self.c = {k: RGBColor.from_string(v.upper()) for k, v in tokens.items()}
        self.hex = tokens
        self.doc = Document()
        self._estilos()

    def _estilos(self) -> None:
        estilos = self.doc.styles
        normal = estilos["Normal"]
        normal.font.name = CUERPO
        normal.font.size = Pt(10.5)
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.25
        for nombre, tam in (("Title", 30), ("Heading 1", 18), ("Heading 2", 13), ("Heading 3", 11.5)):
            estilo = estilos[nombre]
            estilo.font.name = TITULOS
            estilo.font.size = Pt(tam)
            estilo.font.bold = True
            estilo.font.color.rgb = self.c["brand-purple"] if nombre != "Heading 3" else self.c["brand-deep"]

    # Inline
    def _inline(self, parrafo, nodo: Nodo, negrita: bool = False) -> None:
        for h in nodo.hijos:
            if isinstance(h, str):
                texto = re.sub(r"\s+", " ", h)
                if texto.strip() or texto == " ":
                    parrafo.add_run(texto).bold = negrita or None
            elif h.tag == "br":
                parrafo.add_run().add_break()
            elif h.tag in ("b", "strong"):
                self._inline(parrafo, h, True)
            elif h.tag == "a":
                run = parrafo.add_run(h.texto())
                run.bold = negrita or None
                run.font.color.rgb = self.c["brand-purple"]
                href = h.attrs.get("href", "")
                if href.startswith("http") and href not in h.texto():
                    parrafo.add_run(f" ({href})").font.size = Pt(8.5)
            else:
                self._inline(parrafo, h, negrita)

    def _parrafo(self, nodo: Nodo, estilo: str | None = None):
        parrafo = self.doc.add_paragraph(style=estilo)
        self._inline(parrafo, nodo)
        return parrafo

    # Bloques
    def bloque(self, nodo) -> None:
        if isinstance(nodo, str):
            if nodo.strip():
                self.doc.add_paragraph(nodo.strip())
            return
        clases, tag = nodo.clases, nodo.tag
        if tag == "h2":
            self._parrafo(nodo, "Heading 1")
        elif tag == "h3":
            self._parrafo(nodo, "Heading 2")
        elif tag == "p" and "campo" in clases:
            self.campo(nodo)
        elif tag == "p":
            parrafo = self._parrafo(nodo)
            if "entrada" in clases:
                for run in parrafo.runs:
                    run.font.size = Pt(12)
                    run.font.color.rgb = self.c["neutral-600"]
            elif "nota" in clases or "medir" in clases:
                _sombrear(parrafo._p.get_or_add_pPr(), self.hex["purple-tint-light"])
        elif tag == "table":
            self.tabla(nodo)
        elif tag in ("ul", "ol"):
            estilo = "List Number" if tag == "ol" else "List Bullet"
            for li in (h for h in nodo.hijos if isinstance(h, Nodo) and h.tag == "li"):
                parrafo = self.doc.add_paragraph(style=estilo)
                self._inline(parrafo, li)
        elif "tarjeta" in clases:
            for h in nodo.hijos:
                if isinstance(h, Nodo) and h.tag == "h3":
                    self._parrafo(h, "Heading 3")
                else:
                    self.bloque(h)
        else:
            for h in nodo.hijos:
                self.bloque(h)

    def campo(self, nodo: Nodo) -> None:
        parrafo = self.doc.add_paragraph()
        parrafo.add_run(nodo.texto() + ": ").bold = True
        parrafo.add_run("_" * 48).font.color.rgb = self.c["neutral-300"]

    def tabla(self, nodo: Nodo) -> None:
        filas = [n for n in self._buscar(nodo, "tr")]
        if not filas:
            return
        columnas = max(
            len([c for c in f.hijos if isinstance(c, Nodo) and c.tag in ("th", "td")]) for f in filas
        )
        tabla = self.doc.add_table(rows=0, cols=columnas)
        tabla.style = "Table Grid"
        tabla.alignment = WD_TABLE_ALIGNMENT.CENTER
        for fila in filas:
            celdas = [c for c in fila.hijos if isinstance(c, Nodo) and c.tag in ("th", "td")]
            destino = tabla.add_row().cells
            for i, celda in enumerate(celdas):
                parrafo = destino[i].paragraphs[0]
                self._inline(parrafo, celda, celda.tag == "th")
                if celda.tag == "th":
                    _sombrear(destino[i]._tc.get_or_add_tcPr(), self.hex["purple-tint-light"])
        self.doc.add_paragraph()

    def _buscar(self, nodo: Nodo, tag: str):
        for h in nodo.hijos:
            if isinstance(h, Nodo):
                if h.tag == tag:
                    yield h
                else:
                    yield from self._buscar(h, tag)

    # Documento
    def portada(self, meta: dict) -> None:
        self.doc.add_paragraph(f"{meta['codigo']} · {meta['eyebrow']}").runs[0].font.color.rgb = self.c[
            "brand-purple"
        ]
        self.doc.add_paragraph(meta["titulo"], style="Title")
        bajada = self.doc.add_paragraph(meta["bajada"])
        bajada.runs[0].font.size = Pt(13)
        bajada.runs[0].font.color.rgb = self.c["neutral-600"]
        for linea in meta["pie"]:
            self.doc.add_paragraph(linea).runs[0].font.size = Pt(9)
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def hoja(self, html: str, ultima: bool) -> None:
        arbol = _Arbol()
        arbol.feed(html)
        for h in arbol.raiz.hijos:
            self.bloque(h)
        if not ultima:
            self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def guardar(self, ruta: Path, meta: dict) -> None:
        nucleo = self.doc.core_properties
        nucleo.title = meta["titulo"]
        nucleo.author = "BLANDSKRON SpA"
        nucleo.subject = meta["codigo"]
        nucleo.keywords = meta.get("ui", {}).get("palabras", "BEAIF, inteligencia artificial, gobernanza")
        pie = self.doc.sections[0].footer.paragraphs[0]
        pie.text = f"{meta['codigo']} · {meta['titulo']} · BEAIF · {meta['licencia']} · blandskron.cl"
        pie.runs[0].font.size = Pt(8)
        self.doc.save(ruta)


def exportar(meta: dict, hojas: list[str], ruta: Path, tokens_css: Path) -> None:
    exportador = Exportador(leer_tokens(tokens_css))
    exportador.portada(meta)
    for i, hoja in enumerate(hojas):
        exportador.hoja(hoja, i == len(hojas) - 1)
    exportador.guardar(ruta, meta)
