"""Vistas principales del núcleo de blandskron.cl."""

from django import forms
from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render

SPRITE_ICONS = (
    "flecha-der",
    "flecha-abajo",
    "externo",
    "ok",
    "simbolo-b",
    "documento",
    "capas",
    "buscar",
    "agente",
    "rayo",
    "equipo",
    "engranaje",
    "caja",
    "brujula",
    "sol",
    "luna",
    "correo",
    "menu",
    "cerrar",
    "mas",
    "alerta",
    "monitor",
    "descargar",
)


class GuiaFormularioDemo(forms.Form):
    nombre = forms.CharField(
        label="Nombre y apellido",
        max_length=120,
        help_text="Estado normal válido.",
    )
    correo = forms.EmailField(
        label="Correo corporativo",
        error_messages={"invalid": "Ingresa un correo corporativo válido."},
    )
    empresa = forms.CharField(
        label="Empresa (deshabilitado)",
        required=False,
    )
    foco_demo = forms.CharField(
        label="Campo en foco simulado (.es-foco)",
        required=False,
    )
    interes = forms.ChoiceField(
        label="¿Qué te interesa?",
        choices=(
            ("agentes_ia", "Agentes de IA"),
            ("rag", "RAG"),
            ("automatizacion", "Automatización"),
            ("software", "Software a medida"),
        ),
        widget=forms.RadioSelect,
    )
    consentimiento = forms.BooleanField(
        label="Acepto que BLANDSKRON SpA use estos datos para responder mi solicitud.",
        required=True,
    )


def cota(request: HttpRequest) -> HttpResponse:
    if not settings.DEBUG:
        raise Http404
    tema = request.GET.get("tema", "").strip().lower()
    if tema not in {"light", "dark"}:
        tema = ""

    form_demo = GuiaFormularioDemo(
        data={
            "nombre": "Bastián Landskron",
            "correo": "correo-invalido",
            "empresa": "BLANDSKRON SpA",
            "foco_demo": "Evaluación arquitectura RAG",
            "interes": "agentes_ia",
            "consentimiento": "on",
        }
    )
    form_demo.is_valid()

    soluciones_demo = (
        {
            "numero": "01",
            "nombre": "IA generativa y agentes",
            "resumen": (
                "Agentes que razonan, consultan sistemas y ejecutan tareas de negocio "
                "con supervisión humana y trazabilidad completa."
            ),
            "etiquetas": ("Agentes", "MCP", "Copilotos"),
            "url": "#guia-formularios",
        },
        {
            "numero": "02",
            "nombre": "RAG y conocimiento corporativo",
            "resumen": (
                "Convierte manuales, contratos y procedimientos en respuestas precisas, "
                "con fuentes citadas y permisos por usuario."
            ),
            "etiquetas": ("RAG", "Búsqueda semántica", "Embeddings"),
            "url": "#guia-formularios",
        },
    )

    plataformas_demo = (
        {
            "categoria": "Framework Python · Open source",
            "estado": "Publicado 1.0.4",
            "nombre": "Agnara",
            "resumen": (
                "Define una capacidad de negocio una sola vez y expónla tanto a aplicaciones "
                "web por HTTP como a agentes de IA por MCP."
            ),
            "url": "https://github.com/Blandskron/agnara",
            "cta": "Ver en GitHub",
            "destacada": True,
            "marca": True,
        },
        {
            "categoria": "Inteligencia documental · RAG",
            "estado": "Demo documentada",
            "nombre": "KronDocs",
            "resumen": (
                "Plataforma de búsqueda documental con ingesta, OCR, búsqueda híbrida "
                "y respuestas asistidas por IA con referencias a las fuentes."
            ),
            "url": "https://github.com/Blandskron/KronDocs",
            "cta": "Ver en GitHub",
            "destacada": True,
            "marca": False,
        },
    )

    caso_demo = {
        "sector": "Servicios · Atención al cliente",
        "titulo": "Asistente RAG para mesa de soporte",
        "desafio": "Equipos buscando procedimientos en cientos de documentos internos.",
        "solucion": "Recuperación aumentada con fuentes citadas y escalamiento humano.",
        "resultado": "",
    }

    avisos_demo = (
        {"tags": "success", "message": "Solicitud registrada correctamente."},
        {"tags": "warning", "message": "Entorno de referencia visual habilitado solo en DEBUG."},
    )

    return render(
        request,
        "core/cota.html",
        {
            "page_title": "Guía visual Blandskron v2 · BLANDSKRON SpA",
            "robots_directive": "noindex, nofollow",
            "tema": tema,
            "columnas": range(1, 13),
            "iconos": SPRITE_ICONS,
            "form_demo": form_demo,
            "soluciones_demo": soluciones_demo,
            "plataformas_demo": plataformas_demo,
            "caso_demo": caso_demo,
            "avisos_demo": avisos_demo,
        },
    )
