"""BEAIF: consistencia del catálogo, rutas, descargas y avisos (roadmap BE-01 a BE-06)."""

import re

from django.conf import settings
from django.test import TestCase

from apps.beaif import content as c

SCRIPT_RE = re.compile(r"<script\b.*?</script>", re.DOTALL)
PLACEHOLDER_RE = re.compile(r"\[[^\]]{3,}\]|\bPENDIENTE\b|\bPOR CONFIRMAR\b", re.IGNORECASE)


class CatalogoTests(TestCase):
    def test_conteos_y_codigos_correlativos(self) -> None:
        self.assertEqual(len(c.PILARES), 8)
        self.assertTrue(all(len(p.documentos) == 4 for p in c.PILARES))
        self.assertEqual([d.codigo for d in c.DOCUMENTOS], [f"AI-{i:03d}" for i in range(1, 33)])
        self.assertEqual([t.codigo for t in c.PLANTILLAS], [f"TPL-{i:03d}" for i in range(1, 21)])
        self.assertEqual([r.codigo for r in c.REGISTROS], [f"REG-{i:03d}" for i in range(1, 16)])
        self.assertEqual(c.TOTALES["instrumentos"], 67)
        self.assertEqual(len(c.PASOS), 10)
        self.assertEqual(len(c.ESTRUCTURA), 20)

    def test_cada_etapa_construye_ocho_documentos(self) -> None:
        for etapa in c.ETAPAS:
            self.assertEqual(sum(d.etapa == etapa.numero for d in c.DOCUMENTOS), 8)
        self.assertEqual({t.etapa for t in c.PLANTILLAS}, {1, 2, 3, 4})
        self.assertEqual({r.etapa for r in c.REGISTROS}, {1, 2, 3, 4})

    def test_slugs_y_archivos_unicos(self) -> None:
        archivos = [i.archivo_base for i in c.todos_los_descargables()]
        self.assertEqual(len(archivos), len(set(archivos)))
        self.assertEqual(len({p.slug for p in c.PILARES}), 8)

    def test_referencias_oficiales_https(self) -> None:
        for ref in c.REFERENCIAS:
            self.assertTrue(ref.url.startswith("https://"), ref.nombre)


class DescargasTests(TestCase):
    def test_todo_archivo_publicado_esta_referenciado(self) -> None:
        carpeta = settings.BASE_DIR / "static" / c.CARPETA_ESTATICA
        esperados = {f"{i.archivo_base}.{ext}" for i in c.todos_los_descargables() for ext, _ in c.FORMATOS}
        sobrantes = {p.name for p in carpeta.iterdir()} - esperados
        self.assertFalse(sobrantes, f"Archivos sin referencia en content.py: {sobrantes}")

    def test_cada_fuente_tiene_pdf_y_docx(self) -> None:
        fuentes = settings.BASE_DIR / "guias" / "beaif"
        for item in c.todos_los_descargables():
            if (fuentes / f"{item.archivo_base}.html").is_file():
                formatos = {etiqueta for etiqueta, _, _ in item.descargas}
                self.assertTrue({"PDF", "Word"} <= formatos, item.codigo)

    def test_guia_del_framework_publicada_en_portada(self) -> None:
        self.assertTrue(c.GUIA.descargas)
        html = self.client.get(c.RUTA, secure=True).content.decode()
        self.assertIn(f'download="{c.GUIA.archivo_base}.pdf"', html)


class RutasTests(TestCase):
    def test_rutas_publicas(self) -> None:
        for ruta in c.rutas():
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta, secure=True)
                self.assertEqual(respuesta.status_code, 200)
                html = respuesta.content.decode()
                self.assertEqual(html.count("<h1"), 1)
                self.assertIn('class="especial-header"', html)
                self.assertIn('class="sep"', html)
                self.assertIn("No está afiliado ni respaldado por OpenAI", html)
                self.assertIn(f'rel="canonical" href="{settings.SITE_URL}{ruta}"', html)
                self.assertIsNone(PLACEHOLDER_RE.search(SCRIPT_RE.sub("", html)), ruta)
                self.assertNotIn("AI Strategy Brief", html)

    def test_pilar_inexistente_devuelve_404(self) -> None:
        self.assertEqual(self.client.get(c.RUTA + "pilares/no-existe/", secure=True).status_code, 404)

    def test_pilar_lista_sus_documentos_y_navegacion(self) -> None:
        pilar = c.PILARES[1]
        html = self.client.get(pilar.url, secure=True).content.decode()
        for doc in pilar.documentos:
            self.assertIn(doc.codigo, html)
        self.assertIn(c.PILARES[0].url, html)
        self.assertIn(c.PILARES[2].url, html)

    def test_sitemap_y_llms_incluyen_beaif(self) -> None:
        sitemap = self.client.get("/sitemap.xml", secure=True).content.decode()
        for ruta in c.rutas():
            self.assertIn(f"{settings.SITE_URL}{ruta}</loc>", sitemap)
        self.assertIn("/beaif/", self.client.get("/llms.txt", secure=True).content.decode())


class FuentesTests(TestCase):
    """Fuentes de los documentos base (guias/beaif/) y registros XLSX."""

    def test_fuentes_sin_marcadores(self) -> None:
        for fuente in (settings.BASE_DIR / "guias" / "beaif").glob("*.html"):
            with self.subTest(fuente=fuente.name):
                self.assertIsNone(PLACEHOLDER_RE.search(fuente.read_text(encoding="utf-8")))

    def test_cada_fuente_corresponde_a_un_descargable(self) -> None:
        esperados = {i.archivo_base for i in c.todos_los_descargables()}
        for fuente in (settings.BASE_DIR / "guias" / "beaif").glob("*.html"):
            if not fuente.name.startswith("_") and fuente.stem != "base":
                self.assertIn(fuente.stem, esperados, fuente.name)

    def test_registros_definidos_tienen_xlsx_con_columnas(self) -> None:
        import sys

        from openpyxl import load_workbook

        sys.path.insert(0, str(settings.BASE_DIR / "guias"))
        from registros_beaif import REGISTROS

        carpeta = settings.BASE_DIR / "static" / c.CARPETA_ESTATICA
        for registro in c.REGISTROS:
            if registro.codigo not in REGISTROS:
                continue
            with self.subTest(registro=registro.codigo):
                libro = load_workbook(carpeta / f"{registro.archivo_base}.xlsx")
                self.assertEqual(libro.sheetnames, ["Instrucciones", "Registro"])
                columnas = [celda.value for celda in libro["Registro"][1]]
                self.assertEqual(columnas, [n for n, _, _ in REGISTROS[registro.codigo]["columnas"]])
                self.assertEqual(libro["Registro"].max_row, 1, "Sin datos de ejemplo")

    def test_codigos_citados_existen(self) -> None:
        existentes = {i.codigo for i in c.todos_los_descargables()}
        for fuente in (settings.BASE_DIR / "guias" / "beaif").glob("*.html"):
            citados = set(re.findall(r"\b(?:AI|TPL|REG)-\d{3}\b", fuente.read_text(encoding="utf-8")))
            with self.subTest(fuente=fuente.name):
                self.assertFalse(citados - existentes)

    def test_listas_de_registros_validas_para_excel(self) -> None:
        import sys

        sys.path.insert(0, str(settings.BASE_DIR / "guias"))
        from registros_beaif import REGISTROS

        for codigo, definicion in REGISTROS.items():
            for nombre, _, opciones in definicion["columnas"]:
                with self.subTest(registro=codigo, columna=nombre):
                    self.assertFalse(any("," in o for o in opciones))
                    self.assertLessEqual(len(",".join(opciones)) + 2, 255)

    def test_framework_completo_publicado(self) -> None:
        """La portada del sitio anuncia 32 documentos, 20 plantillas y 15 registros descargables."""
        self.assertEqual((len(c.DOCUMENTOS), len(c.PLANTILLAS), len(c.REGISTROS)), (32, 20, 15))
        for item in c.todos_los_descargables():
            with self.subTest(codigo=item.codigo):
                esperados = {"xlsx"} if isinstance(item, c.Registro) else {"pdf", "docx"}
                publicados = {nombre.rsplit(".", 1)[1] for _, _, nombre in item.descargas}
                self.assertTrue(esperados <= publicados, publicados)
