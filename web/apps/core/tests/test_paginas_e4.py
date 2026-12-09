"""Pruebas de portada, /empresa/, páginas legales y errores (BSK-041..044, 046, 049, 050)."""

from django.template.loader import render_to_string
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse

from apps.core import views as core_views
from apps.servicios.content import SERVICIOS


class PortadaYEmpresaTests(TestCase):
    def test_portada_renderiza_todas_las_secciones_y_formulario_real(self) -> None:
        resp = self.client.get(reverse("core:inicio"))
        self.assertEqual(resp.status_code, 200)
        html = resp.content.decode("utf-8")

        for seccion_id in (
            'id="inicio"',
            'id="soluciones"',
            'id="ia-agentica"',
            'id="industrias"',
            'id="modelos"',
            'id="plataformas"',
            'id="confianza"',
            'id="insights"',
            'id="talento"',
            'id="contacto"',
        ):
            self.assertIn(seccion_id, html)

        # 8 soluciones enlazadas a sus rutas de detalle
        for s in SERVICIOS:
            self.assertIn(f'href="{s.url}"', html)

        # 6 pestañas ARIA de industrias renderizadas en servidor
        self.assertEqual(html.count('role="tab"'), 6)
        self.assertEqual(html.count('role="tabpanel"'), 6)

        # Rotador del hero y principio Blandskron
        self.assertIn('id="rotator"', html)
        self.assertIn("data-phrases=", html)
        self.assertIn("La buena tecnología no necesita impresionar. Necesita funcionar.", html)

        # Formulario conectado a /contacto/ con origen=/
        self.assertIn('action="/contacto/"', html)
        self.assertIn('name="origen" value="/"', html)

    def test_empresa_responde_200(self) -> None:
        resp = self.client.get(reverse("core:empresa"))
        self.assertEqual(resp.status_code, 200)
        html = resp.content.decode("utf-8")
        self.assertIn("BLANDSKRON SpA", html)
        self.assertIn("https://blandskron.com/", html)


class PaginasLegalesTests(TestCase):
    def test_privacidad_incluye_formulario_y_retencion_24_meses(self) -> None:
        resp = self.client.get(reverse("core:privacidad"))
        self.assertEqual(resp.status_code, 200)
        html = resp.content.decode("utf-8")
        self.assertIn("Política de privacidad", html)
        self.assertIn("24 meses", html)
        self.assertIn("formulario de contacto", html.lower())

    def test_terminos_responde_200(self) -> None:
        resp = self.client.get(reverse("core:terminos"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Términos de uso")

    def test_accesibilidad_declara_wcag_22_aa(self) -> None:
        resp = self.client.get(reverse("core:accesibilidad"))
        self.assertEqual(resp.status_code, 200)
        html = resp.content.decode("utf-8")
        self.assertIn("WCAG", html)
        self.assertIn("2.2", html)


class PaginasErrorTests(TestCase):
    @override_settings(DEBUG=False, ALLOWED_HOSTS=["testserver"])
    def test_404_en_produccion_muestra_plantilla_corporativa(self) -> None:
        resp = self.client.get("/ruta-inexistente-para-prueba-404/")
        self.assertEqual(resp.status_code, 404)
        html = resp.content.decode("utf-8")
        self.assertIn("No encontramos esta página.", html)
        self.assertIn('href="/servicios/"', html)
        self.assertIn('href="/contacto/"', html)

    def test_403_muestra_plantilla_corporativa(self) -> None:
        req = RequestFactory().get("/prohibido/")
        resp = core_views.error_403(req)
        self.assertEqual(resp.status_code, 403)
        self.assertIn("No tienes permiso para acceder a esta página.", resp.content.decode("utf-8"))

    def test_500_es_autonoma_y_no_consulta_bd(self) -> None:
        req = RequestFactory().get("/fallo/")
        with self.assertNumQueries(0):
            resp = core_views.error_500(req)
        self.assertEqual(resp.status_code, 500)
        html = resp.content.decode("utf-8")
        self.assertIn("Ocurrió un problema en nuestro servidor.", html)
        self.assertNotIn("style=", html)

    def test_503_renderiza_sin_bd(self) -> None:
        with self.assertNumQueries(0):
            html = render_to_string("errors/503.html")
        self.assertIn("Sitio en mantenimiento.", html)
