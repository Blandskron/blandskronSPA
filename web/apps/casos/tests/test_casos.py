"""Pruebas del modelo Caso, restricción de autorización y visibilidad condicional (BSK-048)."""

from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from apps.casos.models import Caso, casos_visibles


def _crear_caso(
    *,
    slug: str,
    titulo: str = "Caso de prueba",
    autorizado: bool = True,
    publicado: bool = True,
) -> Caso:
    return Caso.objects.create(
        titulo=titulo,
        slug=slug,
        cliente="Empresa de servicios",
        sector="Servicios · Operaciones",
        anio=2026,
        servicio="rag-y-conocimiento-corporativo",
        desafio="Equipos buscando procedimientos en múltiples documentos internos.",
        solucion="Asistente RAG con fuentes citadas y permisos heredados.",
        resultado="Reducción verificada en tiempo de consulta interna.",
        tecnologias="Python, Django, RAG",
        autorizado_por_cliente=autorizado,
        publicado=publicado,
    )


class CasosTests(TestCase):
    def test_check_constraint_impide_publicar_sin_autorizacion(self) -> None:
        with self.assertRaises(IntegrityError), transaction.atomic():
            _crear_caso(slug="sin-autorizacion", autorizado=False, publicado=True)

    def test_borrador_sin_autorizacion_es_valido(self) -> None:
        caso = _crear_caso(slug="borrador-ok", autorizado=False, publicado=False)
        self.assertFalse(caso.publicado)
        self.assertFalse(casos_visibles())

    def test_oculto_en_portada_y_404_con_menos_de_dos_casos_publicados(self) -> None:
        caso = _crear_caso(slug="caso-unico", autorizado=True, publicado=True)
        self.assertFalse(casos_visibles())

        self.assertEqual(self.client.get(reverse("casos:indice")).status_code, 404)
        self.assertEqual(self.client.get(caso.get_absolute_url()).status_code, 404)

        portada = self.client.get(reverse("core:inicio"))
        self.assertEqual(portada.status_code, 200)
        html = portada.content.decode("utf-8")
        self.assertNotIn('id="casos"', html)
        self.assertNotIn('href="#casos"', html)

    def test_visible_en_portada_y_vistas_con_dos_o_mas_casos_publicados(self) -> None:
        c1 = _crear_caso(slug="caso-uno", titulo="Asistente RAG para mesa de ayuda")
        c2 = _crear_caso(slug="caso-dos", titulo="Automatización documental de back office")
        self.assertTrue(casos_visibles())

        indice = self.client.get(reverse("casos:indice"))
        self.assertEqual(indice.status_code, 200)
        self.assertContains(indice, c1.titulo)
        self.assertContains(indice, c2.titulo)

        detalle = self.client.get(c1.get_absolute_url())
        self.assertEqual(detalle.status_code, 200)
        self.assertContains(detalle, c1.titulo)
        self.assertContains(detalle, "Python")

        portada = self.client.get(reverse("core:inicio"))
        self.assertEqual(portada.status_code, 200)
        html = portada.content.decode("utf-8")
        self.assertIn('id="casos"', html)
        self.assertIn('href="#casos"', html)
        self.assertIn(c1.titulo, html)
