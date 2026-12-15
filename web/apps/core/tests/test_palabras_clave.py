"""SEO-E1-005: el mapa de palabras clave asigna un término principal único a cada URL."""

import re
import unicodedata
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

from apps.core.tests.test_qa_rutas_y_consistencia import RUTAS_HTML_PUBLICAS
from apps.products.catalog import pages

MAPA = Path(settings.BASE_DIR) / "docs" / "etapa-1" / "palabras-clave.md"
FILA_RE = re.compile(r"^\| `(?P<url>/[^`]*)` \|(?P<resto>.*)\|\s*$")
ESTADOS = ("Actual", "Prevista")
INTENCIONES = {"Comercial", "Informativa", "Navegacional", "Transaccional"}
PRIORIDADES = {"Alta", "Media", "Baja"}


def _normalizar(termino: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", termino).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^\w\s]", " ", sin_tildes.lower()).split())


def _filas() -> list[dict[str, str]]:
    filas = []
    for linea in MAPA.read_text(encoding="utf-8").splitlines():
        coincidencia = FILA_RE.match(linea)
        if not coincidencia:
            continue
        celdas = [c.strip() for c in coincidencia["resto"].split("|")]
        estado, intencion, principal, secundarios, prioridad = celdas
        filas.append(
            {
                "url": coincidencia["url"],
                "estado": estado,
                "intencion": intencion,
                "principal": principal,
                "secundarios": secundarios,
                "prioridad": prioridad,
            }
        )
    return filas


class MapaPalabrasClaveTests(SimpleTestCase):
    def setUp(self) -> None:
        self.filas = _filas()

    def test_cada_url_tiene_una_sola_fila(self) -> None:
        urls = [f["url"] for f in self.filas]
        repetidas = sorted({u for u in urls if urls.count(u) > 1})
        self.assertEqual(repetidas, [], "URL con más de una fila en el mapa")

    def test_terminos_principales_unicos(self) -> None:
        vistos: dict[str, str] = {}
        for fila in self.filas:
            clave = _normalizar(fila["principal"])
            self.assertTrue(clave, f"{fila['url']}: término principal vacío")
            self.assertNotIn(
                clave,
                vistos,
                f"Término principal «{fila['principal']}» repetido en {fila['url']} y {vistos.get(clave)}",
            )
            vistos[clave] = fila["url"]

    def test_toda_url_publica_actual_esta_en_el_mapa(self) -> None:
        actuales = {f["url"] for f in self.filas if f["estado"] == "Actual"}
        publicas = {*RUTAS_HTML_PUBLICAS, *("/" + ruta for ruta, _ in pages())}
        self.assertEqual(sorted(publicas - actuales), [], "URL pública sin fila en el mapa")
        self.assertEqual(sorted(actuales - publicas), [], "Fila «Actual» que no es una URL pública")

    def test_valores_de_cada_columna(self) -> None:
        for fila in self.filas:
            with self.subTest(url=fila["url"]):
                self.assertTrue(fila["estado"].startswith(ESTADOS), fila["estado"])
                self.assertIn(fila["intencion"], INTENCIONES)
                self.assertIn(fila["prioridad"], PRIORIDADES)
                self.assertTrue(fila["secundarios"], "Faltan términos secundarios")
                if fila["estado"].startswith("Prevista"):
                    self.assertRegex(fila["estado"], r"^Prevista \(0\d\d\)$")
