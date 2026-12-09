"""Vistas principales del núcleo de blandskron.cl."""

from django import forms
from django.conf import settings
from django.http import Http404, HttpRequest, HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string

from apps.casos.models import Caso, casos_visibles
from apps.contacto.forms import ContactoForm
from apps.servicios.content import (
    CERTIFICACIONES,
    CICLO_VIDA_IA,
    FRASES_ROTATIVAS,
    HERO_METRICAS,
    INDUSTRIAS,
    INSIGHTS,
    MODELOS_SERVICIO,
    PILARES_IA,
    PIPELINE_PASOS,
    PLATAFORMAS_PORTADA,
    SERVICIOS,
    TECNOLOGIAS_MARQUEE,
    VALORES_TALENTO,
)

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


def inicio(request: HttpRequest) -> HttpResponse:
    mostrar_casos = casos_visibles()
    casos_publicados = list(Caso.objects.publicados()[:3]) if mostrar_casos else []
    form = ContactoForm(origen_inicial="/")
    return render(
        request,
        "core/inicio.html",
        {
            "page_title": (
                "Blandskron · Inteligencia artificial, automatización y servicios TI para empresas"
            ),
            "page_description": (
                "BLANDSKRON SpA diseña, construye y opera agentes de IA, soluciones RAG, "
                "automatización inteligente y servicios TI para empresas en Chile."
            ),
            "frases_rotativas": FRASES_ROTATIVAS,
            "frases_rotativas_attr": "|".join(FRASES_ROTATIVAS),
            "pipeline_pasos": PIPELINE_PASOS,
            "hero_metricas": HERO_METRICAS,
            "servicios": SERVICIOS,
            "pilares_ia": PILARES_IA,
            "ciclo_vida_ia": CICLO_VIDA_IA,
            "industrias": INDUSTRIAS,
            "modelos_servicio": MODELOS_SERVICIO,
            "plataformas_portada": PLATAFORMAS_PORTADA,
            "mostrar_casos": mostrar_casos,
            "casos_portada": casos_publicados,
            "certificaciones": CERTIFICACIONES,
            "tecnologias_marquee": TECNOLOGIAS_MARQUEE,
            "insights": INSIGHTS,
            "valores_talento": VALORES_TALENTO,
            "form": form,
        },
    )


def empresa(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "core/empresa.html",
        {
            "page_title": "Empresa · BLANDSKRON SpA",
            "page_description": (
                "Conoce a BLANDSKRON SpA: nuestro enfoque de ingeniería en IA aplicada, modelos "
                "de trabajo, certificaciones verificables y equipo en Chile."
            ),
            "seccion_activa": "empresa",
            "hero_metricas": HERO_METRICAS,
            "modelos_servicio": MODELOS_SERVICIO,
            "certificaciones": CERTIFICACIONES,
            "valores_talento": VALORES_TALENTO,
        },
    )


def privacidad(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "legal/privacidad.html",
        {
            "page_title": "Política de privacidad | BLANDSKRON SpA",
            "page_description": (
                "Política de privacidad de blandskron.cl: tratamiento de datos del formulario "
                "de contacto comercial, conservación y ejercicio de derechos."
            ),
        },
    )


def terminos(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "legal/terminos.html",
        {
            "page_title": "Términos de uso | BLANDSKRON SpA",
            "page_description": ("Términos de uso del sitio comercial blandskron.cl de BLANDSKRON SpA."),
        },
    )


def accesibilidad(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "legal/accesibilidad.html",
        {
            "page_title": "Declaración de accesibilidad | BLANDSKRON SpA",
            "page_description": (
                "Compromiso de accesibilidad WCAG 2.2 nivel AA en blandskron.cl y canales "
                "para reportar barreras de acceso."
            ),
        },
    )


def error_403(request: HttpRequest, exception: Exception | None = None) -> HttpResponse:
    return render(
        request,
        "errors/403.html",
        {
            "page_title": "Acceso denegado (403) | BLANDSKRON SpA",
            "robots_directive": "noindex, nofollow",
        },
        status=403,
    )


def error_404(request: HttpRequest, exception: Exception | None = None) -> HttpResponse:
    return render(
        request,
        "errors/404.html",
        {
            "page_title": "Página no encontrada (404) | BLANDSKRON SpA",
            "robots_directive": "noindex, nofollow",
        },
        status=404,
    )


def error_500(request: HttpRequest) -> HttpResponse:
    """Respuesta 500 autónoma: no ejecuta consultas a BD ni context processors."""
    html = render_to_string(
        "errors/500.html",
        {
            "correo": settings.CONTACT_EMAIL_PUBLIC,
        },
    )
    return HttpResponse(html, status=500)
