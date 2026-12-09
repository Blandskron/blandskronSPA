"""Modelos de contacto comercial y registro de leads para blandskron.cl."""

from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models

TELEFONO_VALIDATOR = RegexValidator(
    regex=r"^\+?[0-9 ]{8,20}$",
    message="Ingresa un teléfono válido (formato +56 9 1234 5678).",
)


class Lead(models.Model):
    class Necesidad(models.TextChoices):
        AGENTES_IA = "agentes_ia", "Agentes de IA"
        RAG = "rag", "RAG"
        AUTOMATIZACION = "automatizacion", "Automatización"
        SOFTWARE = "software", "Software a medida"
        DATOS = "datos", "Datos y analítica"
        CIBERSEGURIDAD = "ciberseguridad", "Ciberseguridad"
        SERVICIOS_TI = "servicios_ti", "Servicios TI"
        CONSULTORIA = "consultoria", "Consultoría"
        OTRO = "otro", "Evaluación general"

    class Estado(models.TextChoices):
        NUEVO = "nuevo", "Nuevo"
        CONTACTADO = "contactado", "Contactado"
        EN_PROPUESTA = "en_propuesta", "En propuesta"
        GANADO = "ganado", "Ganado"
        DESCARTADO = "descartado", "Descartado"

    nombre = models.CharField("Nombre y apellido", max_length=120)
    correo = models.EmailField("Correo corporativo", max_length=150)
    empresa = models.CharField("Empresa", max_length=160, blank=True)
    cargo = models.CharField("Cargo", max_length=120, blank=True)
    telefono = models.CharField(
        "Teléfono o WhatsApp",
        max_length=20,
        blank=True,
        validators=[TELEFONO_VALIDATOR],
    )
    necesidad = models.CharField(
        "¿Qué te interesa?",
        max_length=32,
        choices=Necesidad.choices,
        default=Necesidad.AGENTES_IA,
    )
    mensaje = models.TextField(
        "Cuéntanos tu desafío",
        max_length=4000,
        validators=[MinLengthValidator(10, "Describe brevemente tu desafío (mínimo 10 caracteres).")],
    )
    origen = models.CharField("Ruta de origen", max_length=200, blank=True)
    consentimiento_en = models.DateTimeField("Consentimiento otorgado en")
    version_politica = models.CharField("Versión de política", max_length=20)
    estado = models.CharField(
        "Estado",
        max_length=20,
        choices=Estado.choices,
        default=Estado.NUEVO,
        db_index=True,
    )
    notas = models.TextField("Notas internas", blank=True)
    creado_en = models.DateTimeField("Creado en", auto_now_add=True, db_index=True)
    actualizado_en = models.DateTimeField("Actualizado en", auto_now=True)

    class Meta:
        ordering = ("-creado_en",)
        verbose_name = "Lead comercial"
        verbose_name_plural = "Leads comerciales"

    def __str__(self) -> str:
        empresa_sufijo = f" ({self.empresa})" if self.empresa else ""
        return f"{self.nombre}{empresa_sufijo} · {self.get_necesidad_display()}"
