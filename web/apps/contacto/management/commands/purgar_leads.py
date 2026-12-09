"""Comando de retención de datos: anonimiza leads descartados con más de 24 meses (D-09)."""

from datetime import timedelta
from typing import Any

from django.core.management.base import BaseCommand, CommandParser
from django.utils import timezone

from apps.contacto.models import Lead

CORREO_ANONIMIZADO = "anonimizado@blandskron.invalid"
MENSAJE_ANONIMIZADO = "[Datos personales anonimizados por política de retención]"


class Command(BaseCommand):
    help = "Anonimiza leads en estado 'descartado' cuya última actualización supere el plazo de retención."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument(
            "--meses",
            type=int,
            default=24,
            help="Plazo de conservación en meses antes de anonimizar (por defecto: 24).",
        )

    def handle(self, *args: Any, **options: Any) -> str:
        meses = max(1, int(options["meses"]))
        limite = timezone.now() - timedelta(days=meses * 30)
        candidatos = Lead.objects.filter(
            estado=Lead.Estado.DESCARTADO,
            actualizado_en__lt=limite,
        ).exclude(correo=CORREO_ANONIMIZADO)

        total = candidatos.update(
            nombre="Contacto anonimizado",
            correo=CORREO_ANONIMIZADO,
            empresa="",
            cargo="",
            telefono="",
            mensaje=MENSAJE_ANONIMIZADO,
            notas="",
            actualizado_en=timezone.now(),
        )
        resumen = f"Leads descartados anonimizados (>{meses} meses): {total}."
        self.stdout.write(self.style.SUCCESS(resumen))
        return resumen
