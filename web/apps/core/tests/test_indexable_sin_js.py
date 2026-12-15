"""SEO-E1-006: el HTML del servidor es indexable sin ejecutar JavaScript.

Django renderiza cada página en el servidor, así que no se agrega SSR, SSG ni prerendering.
Estas pruebas leen la respuesta tal como la recibe un rastreador que no ejecuta JS y
verifican el contenido esencial: H1, párrafos principales y enlaces dentro de `<main>`.
"""

from html.parser import HTMLParser
from pathlib import Path
from unittest import mock

from django.conf import settings
from django.test import TestCase, override_settings

from apps.core.tests.test_enlaces import RELEASE_FALSO
from apps.core.tests.test_qa_rutas_y_consistencia import RUTAS_HTML_PUBLICAS
from apps.products.catalog import pages
from apps.servicios.content import FRASES_ROTATIVAS, INDUSTRIAS

VACIOS = frozenset(
    (
        "area",
        "base",
        "br",
        "col",
        "embed",
        "hr",
        "img",
        "input",
        "link",
        "meta",
        "source",
        "track",
        "use",
        "wbr",
    )
)
MIN_TEXTO_MAIN = 200
CSS_COMPONENTES = Path(settings.BASE_DIR) / "static" / "css" / "components.css"


class _ContenidoSinJS(HTMLParser):
    """Extrae lo que ve un rastreador sin JS: H1, párrafos, enlaces y bloques `hidden` en `<main>`."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.pila: list[tuple[str, bool]] = []
        self.clase_body = ""
        self.h1: list[str] = []
        self.parrafos: list[str] = []
        self.texto_main: list[str] = []
        self.enlaces: list[str] = []
        self.ocultos: list[str] = []
        self.scripts_inline = 0
        self._texto_h1: list[str] | None = None
        self._texto_p: list[str] | None = None

    @property
    def en_main(self) -> bool:
        return any(tag == "main" for tag, _ in self.pila)

    @property
    def en_oculto(self) -> bool:
        return any(oculto for _, oculto in self.pila)

    def handle_starttag(self, tag, attrs):
        datos = {k: v or "" for k, v in attrs}
        if tag == "body":
            self.clase_body = datos.get("class", "")
        if tag == "script" and "src" not in datos and datos.get("type") != "application/ld+json":
            self.scripts_inline += 1
        if tag in VACIOS:
            return
        oculto = "hidden" in datos
        if oculto and self.en_main:
            self.ocultos.append(f"{tag}.{datos.get('class', '')}")
        self.pila.append((tag, oculto))
        if not self.en_main or self.en_oculto:
            return
        if tag == "h1":
            self._texto_h1 = []
        elif tag == "p":
            self._texto_p = []
        elif tag == "a" and datos.get("href"):
            self.enlaces.append(datos["href"])

    def handle_endtag(self, tag):
        if tag in VACIOS:
            return
        if tag == "h1" and self._texto_h1 is not None:
            self.h1.append(" ".join("".join(self._texto_h1).split()))
            self._texto_h1 = None
        if tag == "p" and self._texto_p is not None:
            self.parrafos.append(" ".join("".join(self._texto_p).split()))
            self._texto_p = None
        while self.pila:
            abierto, _ = self.pila.pop()
            if abierto == tag:
                break

    def handle_data(self, data):
        if self.en_main and not self.en_oculto and self.pila[-1][0] not in ("script", "style"):
            self.texto_main.append(data)
        if self._texto_h1 is not None:
            self._texto_h1.append(data)
        if self._texto_p is not None:
            self._texto_p.append(data)


@override_settings(BLANDSKRON_WHATSAPP="+56912345678")
class IndexableSinJSTests(TestCase):
    def _analizar(self, ruta: str) -> _ContenidoSinJS:
        respuesta = self.client.get(ruta, secure=True)
        self.assertEqual(respuesta.status_code, 200, ruta)
        parser = _ContenidoSinJS()
        parser.feed(respuesta.content.decode("utf-8"))
        return parser

    def _verificar(self, ruta: str) -> None:
        contenido = self._analizar(ruta)
        self.assertIn("no-js", contenido.clase_body.split(), f"{ruta}: <body> sin clase no-js")
        self.assertEqual(len(contenido.h1), 1, f"{ruta}: debe haber un <h1> visible en <main>")
        self.assertTrue(contenido.h1[0], f"{ruta}: <h1> vacío")
        self.assertTrue(any(contenido.parrafos), f"{ruta}: <main> sin párrafos sin JS")
        texto = len(" ".join("".join(contenido.texto_main).split()))
        self.assertGreaterEqual(texto, MIN_TEXTO_MAIN, f"{ruta}: contenido principal escaso sin JS")
        self.assertTrue(contenido.enlaces, f"{ruta}: <main> sin enlaces sin JS")
        self.assertEqual(contenido.scripts_inline, 0, f"{ruta}: script en línea")
        # Lo único oculto por atributo son los paneles de pestañas, que `.no-js` vuelve a mostrar.
        for oculto in contenido.ocultos:
            self.assertTrue(oculto.startswith("div.panel"), f"{ruta}: contenido oculto sin JS: {oculto}")

    def test_rutas_publicas_del_sitio(self) -> None:
        for ruta in RUTAS_HTML_PUBLICAS:
            with self.subTest(ruta=ruta):
                self._verificar(ruta)

    @mock.patch("apps.products.views.load_releases", return_value=RELEASE_FALSO)
    def test_rutas_de_productos(self, _releases) -> None:
        for path, _datos in pages():
            with self.subTest(ruta=path):
                self._verificar("/" + path)

    def test_portada_entrega_todas_las_industrias_y_la_primera_frase(self) -> None:
        html = self.client.get("/", secure=True).content.decode("utf-8")
        self.assertIn(FRASES_ROTATIVAS[0], html)
        for industria in INDUSTRIAS:
            with self.subTest(industria=industria.slug):
                self.assertIn(f'id="panel-{industria.slug}"', html)
                self.assertIn(industria.titular, html)
                for uso in industria.usos:
                    self.assertIn(uso.titulo, html)

    def test_paneles_ocultos_se_muestran_sin_js(self) -> None:
        css = CSS_COMPONENTES.read_text(encoding="utf-8")
        self.assertIn(".no-js .panel[hidden]", css)
