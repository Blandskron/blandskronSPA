"""Modelos de casos publicados (BSK-048, `D-03`)."""

from django.db import models
from django.db.models import Q
from django.urls import reverse

from apps.servicios.content import SERVICIOS

MINIMO_CASOS_PUBLICOS = 2

SERVICIO_CHOICES = tuple((s.slug, s.nombre) for s in SERVICIOS)


class CasoQuerySet(models.QuerySet["Caso"]):
    def publicados(self) -> "CasoQuerySet":
        return self.filter(publicado=True, autorizado_por_cliente=True)


class Caso(models.Model):
    titulo = models.CharField("Título", max_length=160)
    slug = models.SlugField("Slug", max_length=160, unique=True)
    cliente = models.CharField(
        "Cliente",
        max_length=160,
        help_text="Puede ser descriptivo, por ejemplo «Empresa de servicios».",
    )
    sector = models.CharField("Sector · área", max_length=120)
    anio = models.PositiveSmallIntegerField("Año", null=True, blank=True)
    servicio = models.CharField("Solución", max_length=60, choices=SERVICIO_CHOICES)
    desafio = models.TextField("Desafío")
    solucion = models.TextField("Solución aplicada")
    resultado = models.TextField("Resultado", blank=True)
    tecnologias = models.CharField(
        "Tecnologías", max_length=240, blank=True, help_text="Separadas por comas."
    )
    autorizado_por_cliente = models.BooleanField("Autorizado por el cliente", default=False)
    publicado = models.BooleanField("Publicado", default=False)
    orden = models.PositiveSmallIntegerField("Orden", default=0)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    objects = CasoQuerySet.as_manager()

    class Meta:
        ordering = ("orden", "-anio", "titulo")
        verbose_name = "Caso"
        verbose_name_plural = "Casos"
        constraints = [
            models.CheckConstraint(
                condition=Q(publicado=False) | Q(autorizado_por_cliente=True),
                name="caso_publicado_requiere_autorizacion",
            ),
        ]

    def __str__(self) -> str:
        return self.titulo

    def get_absolute_url(self) -> str:
        return reverse("casos:detalle", args=[self.slug])

    @property
    def lista_tecnologias(self) -> list[str]:
        return [t.strip() for t in self.tecnologias.split(",") if t.strip()]


def casos_visibles() -> bool:
    """Indica si la sección Casos debe mostrarse (≥ 2 casos publicados y autorizados)."""
    return Caso.objects.publicados().count() >= MINIMO_CASOS_PUBLICOS
