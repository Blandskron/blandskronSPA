"""Contenido de BLANDSKRON Enterprise AI Framework (BEAIF).

Fuentes verificadas el 13 de diciembre de 2026 (decisión D-05 en docs/beaif/README.md).
Las descripciones son propias de BLANDSKRON SpA; los nombres de terceros se citan solo como referencia.
"""

from dataclasses import dataclass, field
from functools import cache

from django.conf import settings
from django.utils.text import slugify

RUTA = "/beaif/"
CARPETA_ESTATICA = "beaif"
LICENCIA = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/deed.es")
AVISO_INDEPENDENCIA = (
    "BEAIF es un marco independiente de BLANDSKRON SpA. No está afiliado ni respaldado por OpenAI, "
    "ISO, NIST ni otras organizaciones citadas. Usarlo no otorga certificaciones ni acredita "
    "cumplimiento normativo."
)
FORMATOS = (("pdf", "PDF"), ("docx", "Word"), ("xlsx", "Excel"))


@cache
def archivos_publicados() -> frozenset[str]:
    """Nombres de archivo presentes en static/beaif/. Se calcula una vez por proceso, no por visita."""
    carpeta = settings.BASE_DIR / "static" / CARPETA_ESTATICA
    if not carpeta.is_dir():
        return frozenset()
    return frozenset(p.name for p in carpeta.iterdir() if p.is_file())


class _Descargable:
    codigo: str
    titulo: str
    original: str

    @property
    def archivo_base(self) -> str:
        """Nombre de archivo. Las traducciones guardan en `original` el título español del archivo."""
        return slugify(f"{self.codigo} {self.original or self.titulo}")

    @property
    def descargas(self) -> tuple[tuple[str, str, str], ...]:
        """(etiqueta, ruta estática, nombre de archivo) de cada formato publicado."""
        publicados = archivos_publicados()
        salida = []
        for extension, etiqueta in FORMATOS:
            nombre = f"{self.archivo_base}.{extension}"
            if nombre in publicados:
                salida.append((etiqueta, f"{CARPETA_ESTATICA}/{nombre}", nombre))
        return tuple(salida)


@dataclass(frozen=True)
class Documento(_Descargable):
    codigo: str
    titulo: str
    temas: tuple[str, ...]
    etapa: int
    original: str = field(default="", compare=False)


@dataclass(frozen=True)
class Plantilla(_Descargable):
    codigo: str
    titulo: str
    finalidad: str
    etapa: int
    original: str = field(default="", compare=False)


@dataclass(frozen=True)
class Registro(_Descargable):
    codigo: str
    titulo: str
    etapa: int
    original: str = field(default="", compare=False)


@dataclass(frozen=True)
class Pilar:
    numero: str
    slug: str
    titulo: str
    proposito: str
    responsables: str
    documentos: tuple[Documento, ...]
    prefijo: str = field(default=RUTA + "pilares/", compare=False)

    @property
    def url(self) -> str:
        return f"{self.prefijo}{self.slug}/"


@dataclass(frozen=True)
class Principio:
    nombre: str
    traduccion: str
    descripcion: str
    pilares: str


@dataclass(frozen=True)
class Paso:
    numero: str
    titulo: str
    descripcion: str


@dataclass(frozen=True)
class Etapa:
    numero: int
    titulo: str
    descripcion: str


@dataclass(frozen=True)
class Referencia:
    nombre: str
    aplicacion: str
    url: str


def _doc(codigo: str, titulo: str, temas: str, etapa: int) -> Documento:
    return Documento(codigo, titulo, tuple(t.strip() for t in temas.split(";")), etapa)


PILARES: tuple[Pilar, ...] = (
    Pilar(
        "01",
        "estrategia-y-liderazgo",
        "Estrategia y liderazgo",
        "Define por qué la organización implementará inteligencia artificial, qué objetivos persigue y "
        "cómo dirigirá la transformación.",
        "Directorio, gerencia general, liderazgo de IA y transformación digital.",
        (
            _doc(
                "AI-001",
                "Estrategia corporativa de IA",
                "Visión, misión y propósito; objetivos estratégicos; alineación con el negocio; alcance; "
                "beneficios esperados; principios; metas",
                1,
            ),
            _doc(
                "AI-002",
                "Evaluación de madurez organizacional",
                "Diagnóstico actual; capacidades tecnológicas; cultura; infraestructura; calidad de datos; "
                "competencias humanas; brechas; preparación organizacional",
                1,
            ),
            _doc(
                "AI-003",
                "Hoja de ruta corporativa de IA",
                "Fases de implementación; objetivos por período; hitos; dependencias; recursos; "
                "presupuesto; criterios de avance",
                1,
            ),
            _doc(
                "AI-004",
                "Modelo operativo y liderazgo de IA",
                "Patrocinio ejecutivo; comité de IA; responsables; AI Champions; centro de excelencia; "
                "matriz RACI; mecanismos de decisión",
                1,
            ),
        ),
    ),
    Pilar(
        "02",
        "gobernanza-etica-y-cumplimiento",
        "Gobernanza, ética y cumplimiento",
        "Establece las reglas bajo las cuales la inteligencia artificial puede usarse dentro de la "
        "organización.",
        "Comité de IA, legal, cumplimiento y gestión de riesgos.",
        (
            _doc(
                "AI-005",
                "Política corporativa de inteligencia artificial",
                "Usos permitidos, restringidos y prohibidos; alcance; obligaciones; responsabilidades; "
                "autorizaciones; excepciones",
                1,
            ),
            _doc(
                "AI-006",
                "Marco de gobernanza de IA",
                "Estructura de gobierno; niveles de autorización; clasificación de sistemas; supervisión; "
                "trazabilidad; escalamiento; rendición de cuentas",
                1,
            ),
            _doc(
                "AI-007",
                "Marco ético y de IA responsable",
                "Equidad y sesgos; transparencia; explicabilidad; derechos humanos; no discriminación; "
                "supervisión humana; responsabilidad sobre decisiones",
                1,
            ),
            _doc(
                "AI-008",
                "Marco de gestión de riesgos y cumplimiento",
                "Identificación, clasificación y mitigación de riesgos; evaluación de impacto; "
                "obligaciones regulatorias; propiedad intelectual; responsabilidad legal; aceptación de "
                "riesgos",
                1,
            ),
        ),
    ),
    Pilar(
        "03",
        "seguridad-privacidad-y-datos",
        "Seguridad, privacidad y datos",
        "Protege la información y los activos de la organización frente a los riesgos asociados a la "
        "inteligencia artificial.",
        "Seguridad de la información, protección de datos y gobierno de datos.",
        (
            _doc(
                "AI-009",
                "Política de seguridad de IA",
                "Control de acceso; autenticación y autorización; gestión de credenciales; cifrado; "
                "inyección de instrucciones; exfiltración; aislamiento; seguridad de agentes",
                2,
            ),
            _doc(
                "AI-010",
                "Política de privacidad y protección de datos",
                "Datos personales e información sensible; bases legales de tratamiento; anonimización; "
                "retención y eliminación; transferencias internacionales; tratamiento por terceros",
                2,
            ),
            _doc(
                "AI-011",
                "Marco de gobierno de datos y conocimiento",
                "Clasificación de información; calidad; propiedad; permisos; catálogo de datos; "
                "trazabilidad; fuentes autorizadas; bases de conocimiento y acceso mediante RAG",
                2,
            ),
            _doc(
                "AI-012",
                "Plan de respuesta a incidentes de IA",
                "Detección y notificación; clasificación; contención; recuperación; investigación; "
                "comunicación; interrupción de agentes; medidas correctivas",
                2,
            ),
        ),
    ),
    Pilar(
        "04",
        "arquitectura-y-tecnologia",
        "Arquitectura y tecnología",
        "Fija estándares tecnológicos independientes de proveedores, modelos y lenguajes de programación.",
        "Tecnología, arquitectura empresarial, ingeniería de software y especialistas en IA.",
        (
            _doc(
                "AI-013",
                "Arquitectura de referencia de IA",
                "Infraestructura; integración de modelos; APIs; agentes; RAG; MCP; sistemas multiagente; "
                "almacenamiento; interoperabilidad; despliegue local o en la nube",
                2,
            ),
            _doc(
                "AI-014",
                "Estándar de evaluación y selección tecnológica",
                "Selección de modelos y proveedores; capacidades; costos; rendimiento; licencias; "
                "privacidad; dependencia tecnológica; portabilidad",
                2,
            ),
            _doc(
                "AI-015",
                "Estándar de desarrollo e integración de IA",
                "Buenas prácticas de ingeniería; diseño de instrucciones; gestión de contexto; "
                "versionamiento; integración con sistemas existentes; LLMOps y MLOps; pruebas; "
                "documentación",
                2,
            ),
            _doc(
                "AI-016",
                "Estándar de automatización y sistemas agénticos",
                "Niveles de autonomía; permisos de herramientas; límites de ejecución; aprobación humana; "
                "memoria y planificación; trazabilidad; coordinación de agentes; mecanismos de detención",
                2,
            ),
        ),
    ),
    Pilar(
        "05",
        "implementacion-y-operacion",
        "Implementación y operación",
        "Ofrece un proceso repetible para convertir una oportunidad de negocio en una solución de IA en "
        "operación.",
        "Dueños de producto, ingeniería, calidad, operaciones y responsables de procesos de negocio.",
        (
            _doc(
                "AI-017",
                "Metodología de identificación y priorización de oportunidades",
                "Identificación de problemas; análisis de procesos; viabilidad; impacto; esfuerzo; "
                "riesgos; costos; matrices de priorización",
                3,
            ),
            _doc(
                "AI-018",
                "Metodología del ciclo de vida de soluciones de IA",
                "Descubrimiento; diseño; experimentación; prueba de concepto; producto mínimo viable; "
                "piloto; validación; producción; escalamiento; retiro",
                3,
            ),
            _doc(
                "AI-019",
                "Marco de evaluación y aseguramiento de calidad",
                "Evaluaciones funcionales; exactitud; alucinaciones; consistencia; seguridad; "
                "rendimiento; sesgos; pruebas con personas; criterios de aceptación",
                3,
            ),
            _doc(
                "AI-020",
                "Estándar de operación y monitoreo de IA",
                "Observabilidad; disponibilidad; latencia; consumo de tokens; costos; degradación; "
                "mantenimiento y actualizaciones; reversión; continuidad operacional",
                3,
            ),
        ),
    ),
    Pilar(
        "06",
        "personas-cultura-y-adopcion",
        "Personas, cultura y adopción",
        "Convierte la inteligencia artificial en una capacidad de la organización y no solo de la "
        "tecnología.",
        "Personas, gestión del cambio, comunicaciones internas y líderes de área.",
        (
            _doc(
                "AI-021",
                "Estrategia de adopción y gestión del cambio",
                "Barreras culturales; resistencia al cambio; participación de líderes; transformación de "
                "procesos; incentivos; retroalimentación; adopción progresiva",
                3,
            ),
            _doc(
                "AI-022",
                "Plan corporativo de capacitación en IA",
                "Alfabetización; competencias por rol; rutas de aprendizaje; formación ejecutiva y "
                "técnica; evaluaciones; actualización permanente",
                3,
            ),
            _doc(
                "AI-023",
                "Manual de uso responsable de IA para colaboradores",
                "Buenas prácticas; uso cotidiano; verificación de respuestas; información permitida; "
                "confidencialidad; errores frecuentes; reporte de problemas",
                3,
            ),
            _doc(
                "AI-024",
                "Estrategia de comunicación y comunidad de IA",
                "Comunicación interna; comunidades de práctica; AI Champions; difusión de casos; recursos "
                "compartidos; soporte; colaboración entre áreas",
                3,
            ),
        ),
    ),
    Pilar(
        "07",
        "medicion-impacto-y-valor",
        "Medición, impacto y valor",
        "Demuestra con evidencia si la inversión en inteligencia artificial genera resultados reales.",
        "Finanzas, control de gestión, liderazgo de IA y gerencias de negocio.",
        (
            _doc(
                "AI-025",
                "Marco de indicadores y métricas de IA",
                "KPI y OKR; líneas base; productividad; calidad; adopción; satisfacción; eficiencia; "
                "seguridad; frecuencia de medición",
                4,
            ),
            _doc(
                "AI-026",
                "Modelo de evaluación financiera y retorno",
                "Costos de implementación, operación y mantenimiento; costo total de propiedad; retorno "
                "de la inversión; beneficios tangibles e intangibles; costos evitados",
                4,
            ),
            _doc(
                "AI-027",
                "Marco de evaluación del impacto organizacional",
                "Impacto en colaboradores, clientes y procesos; calidad de decisiones; innovación; "
                "accesibilidad; capacidades; sostenibilidad",
                4,
            ),
            _doc(
                "AI-028",
                "Marco de escalamiento y gestión del portafolio de IA",
                "Criterios para escalar, modificar o detener iniciativas; reutilización de capacidades; "
                "asignación de recursos; dependencias; revisión del portafolio",
                4,
            ),
        ),
    ),
    Pilar(
        "08",
        "auditoria-y-mejora-continua",
        "Auditoría y mejora continua",
        "Asegura que la estrategia, las políticas y los sistemas evolucionen junto con la organización y "
        "la tecnología.",
        "Auditoría interna, calidad, comité de IA y transformación digital.",
        (
            _doc(
                "AI-029",
                "Marco de auditoría interna de IA",
                "Auditorías técnicas, operacionales, éticas y regulatorias; evidencias; cumplimiento; "
                "hallazgos; planes correctivos",
                4,
            ),
            _doc(
                "AI-030",
                "Procedimiento de gestión de cambios de IA",
                "Actualización de modelos, proveedores, instrucciones, agentes, permisos e integraciones; "
                "validación de cambios; control de versiones",
                4,
            ),
            _doc(
                "AI-031",
                "Marco de mejora continua e innovación",
                "Lecciones aprendidas; experimentación controlada; investigación tecnológica; revisión de "
                "políticas; ciclos de mejora",
                4,
            ),
            _doc(
                "AI-032",
                "Estándar de gestión documental y trazabilidad",
                "Nomenclatura; versionamiento; responsables; aprobaciones; evidencias; historial de "
                "decisiones; periodicidad de revisión; conservación",
                4,
            ),
        ),
    ),
)

DOCUMENTOS: tuple[Documento, ...] = tuple(d for p in PILARES for d in p.documentos)

PLANTILLAS: tuple[Plantilla, ...] = (
    Plantilla("TPL-001", "Lienzo de caso de uso de IA", "Identificar oportunidades de IA.", 3),
    Plantilla("TPL-002", "Caso de negocio de IA", "Justificar una inversión.", 1),
    Plantilla(
        "TPL-003", "Resumen ejecutivo de estrategia de IA", "Presentar una propuesta a la dirección.", 1
    ),
    Plantilla("TPL-004", "Evaluación de riesgos de IA", "Evaluar riesgos.", 1),
    Plantilla("TPL-005", "Evaluación de impacto de IA", "Evaluar impactos humanos y organizacionales.", 1),
    Plantilla("TPL-006", "Evaluación de privacidad de IA", "Evaluar el tratamiento de datos personales.", 2),
    Plantilla("TPL-007", "Evaluación de proveedores de IA", "Evaluar proveedores.", 2),
    Plantilla("TPL-008", "Evaluación de modelos de IA", "Evaluar y comparar modelos.", 2),
    Plantilla("TPL-009", "Acta de constitución de proyecto de IA", "Formalizar una iniciativa.", 3),
    Plantilla("TPL-010", "Plan de piloto de IA", "Planificar una prueba piloto.", 3),
    Plantilla("TPL-011", "Plan de evaluación de IA", "Definir evaluaciones y métricas.", 3),
    Plantilla("TPL-012", "Plan de supervisión humana", "Establecer la supervisión humana.", 3),
    Plantilla("TPL-013", "Lista de verificación de despliegue", "Validar el paso a producción.", 3),
    Plantilla("TPL-014", "Informe de incidente de IA", "Documentar incidentes.", 2),
    Plantilla("TPL-015", "Plan de adopción de IA", "Planificar la adopción.", 3),
    Plantilla("TPL-016", "Informe de retorno de IA", "Evaluar el retorno de la inversión.", 4),
    Plantilla("TPL-017", "Lista de verificación de auditoría de IA", "Ejecutar auditorías.", 4),
    Plantilla("TPL-018", "Lecciones aprendidas de IA", "Documentar aprendizajes.", 4),
    Plantilla("TPL-019", "Registro de decisión de IA", "Registrar decisiones y su justificación.", 1),
    Plantilla("TPL-020", "Plan de retiro de IA", "Planificar el retiro de sistemas.", 4),
)

REGISTROS: tuple[Registro, ...] = (
    Registro("REG-001", "Inventario de sistemas de inteligencia artificial", 2),
    Registro("REG-002", "Catálogo de modelos autorizados", 2),
    Registro("REG-003", "Catálogo de herramientas autorizadas", 2),
    Registro("REG-004", "Registro de proveedores de IA", 2),
    Registro("REG-005", "Registro corporativo de riesgos", 1),
    Registro("REG-006", "Registro de incidentes", 2),
    Registro("REG-007", "Portafolio de iniciativas de IA", 3),
    Registro("REG-008", "Registro de agentes y automatizaciones", 2),
    Registro("REG-009", "Registro de decisiones y aprobaciones", 1),
    Registro("REG-010", "Registro de capacitaciones y competencias", 3),
    Registro("REG-011", "Registro de indicadores e impacto", 4),
    Registro("REG-012", "Registro de auditorías y acciones correctivas", 4),
    Registro("REG-013", "Registro de excepciones a políticas", 1),
    Registro("REG-014", "Registro de versiones y cambios", 4),
    Registro("REG-015", "Registro de obligaciones regulatorias", 1),
)

GUIA = Plantilla(
    "BEAIF-000",
    "Guía del framework",
    "Visión general de pilares, ciclo, estructura documental y referencias.",
    0,
)

INDEPENDENCIA: tuple[str, ...] = (
    "La organización y su industria",
    "El tamaño y la estructura de la empresa",
    "Los proveedores de inteligencia artificial",
    "Los modelos y tecnologías utilizados",
    "Las áreas de negocio",
    "Los casos de uso particulares",
    "La infraestructura local o en la nube",
    "La IA generativa, predictiva y agéntica",
)

PRINCIPIOS_OPENAI: tuple[Principio, ...] = (
    Principio(
        "Align",
        "Alinear",
        "Conectar la IA con la estrategia, los objetivos y el liderazgo.",
        "Pilares 01 y 07",
    ),
    Principio(
        "Activate", "Activar", "Habilitar a las personas con formación, cultura y adopción.", "Pilar 06"
    ),
    Principio(
        "Amplify",
        "Amplificar",
        "Compartir resultados y escalar capacidades entre equipos.",
        "Pilares 06, 07 y 08",
    ),
    Principio(
        "Accelerate",
        "Acelerar",
        "Facilitar la implementación y acortar los tiempos de decisión.",
        "Pilares 04 y 05",
    ),
    Principio(
        "Govern",
        "Gobernar",
        "Gestionar riesgos y responsabilidades con reglas claras.",
        "Pilares 02, 03 y 08",
    ),
)

PASOS: tuple[Paso, ...] = (
    Paso("01", "Diagnosticar", "Conocer la madurez y la preparación de la organización."),
    Paso("02", "Alinear", "Definir estrategia, objetivos y liderazgo."),
    Paso("03", "Gobernar", "Establecer políticas, riesgos y responsabilidades."),
    Paso("04", "Identificar", "Descubrir y priorizar oportunidades."),
    Paso("05", "Experimentar", "Realizar pruebas de concepto y pilotos."),
    Paso("06", "Evaluar", "Validar calidad, seguridad e impacto."),
    Paso("07", "Implementar", "Desplegar las soluciones aprobadas."),
    Paso("08", "Adoptar", "Capacitar a las personas y transformar procesos."),
    Paso("09", "Medir", "Demostrar resultados y valor generado."),
    Paso("10", "Escalar y mejorar", "Ampliar, modificar o retirar soluciones."),
)

ETAPAS: tuple[Etapa, ...] = (
    Etapa(
        1,
        "Fundamentos organizacionales",
        "Estrategia, madurez, liderazgo, gobernanza, políticas, ética, riesgos y hoja de ruta.",
    ),
    Etapa(
        2,
        "Fundamentos tecnológicos",
        "Seguridad, privacidad, datos, arquitectura, desarrollo, proveedores, agentes e incidentes.",
    ),
    Etapa(
        3,
        "Implementación y adopción",
        "Priorización, ciclo de vida, calidad, operación, capacitación, cultura y comunicación.",
    ),
    Etapa(
        4,
        "Consolidación y escalamiento",
        "Indicadores, retorno, impacto, escalamiento, auditoría y mejora continua.",
    ),
)

ESTRUCTURA: tuple[str, ...] = (
    "Portada e identificación del documento",
    "Control de versiones",
    "Resumen ejecutivo",
    "Propósito",
    "Objetivos generales y específicos",
    "Alcance y aplicabilidad",
    "Definiciones y terminología",
    "Principios fundamentales",
    "Roles y responsabilidades",
    "Desarrollo del contenido",
    "Políticas, estándares o procedimientos aplicables",
    "Controles y mecanismos de validación",
    "Indicadores de cumplimiento",
    "Riesgos y consideraciones",
    "Gestión de excepciones",
    "Documentos relacionados",
    "Referencias normativas y bibliográficas",
    "Frecuencia de revisión",
    "Aprobaciones",
    "Anexos",
)

PRINCIPIOS_BEAIF: tuple[str, ...] = (
    "Agnóstico respecto de tecnologías y proveedores.",
    "Independiente del tamaño y del sector de la organización.",
    "Modular y adaptable al nivel de madurez.",
    "Centrado en las personas.",
    "Orientado a resultados medibles.",
    "Seguro y responsable desde el diseño.",
    "Compatible con estándares internacionales.",
    "Aplicable a empresas privadas e instituciones públicas.",
    "Preparado para sistemas autónomos y agénticos.",
    "Abierto a contribuciones de la comunidad.",
)

REFERENCIAS: tuple[Referencia, ...] = (
    Referencia(
        "OpenAI Academy · AI Leadership",
        "Estrategia, liderazgo y adopción.",
        "https://openai.com/index/expanding-openai-academy-with-new-learning-paths/",
    ),
    Referencia(
        "OpenAI · Staying ahead in the age of AI",
        "Principios de liderazgo Align, Activate, Amplify, Accelerate y Govern.",
        "https://openai.com/business/guides-and-resources/staying-ahead-in-the-age-of-ai",
    ),
    Referencia(
        "OpenAI · AI Champion Programs",
        "Liderazgo y comunidades de práctica.",
        "https://openai.com/academy/champion-programs/",
    ),
    Referencia(
        "ISO/IEC 42001",
        "Sistema de gestión de inteligencia artificial.",
        "https://www.iso.org/standard/42001",
    ),
    Referencia("ISO/IEC 23894", "Gestión de riesgos de IA.", "https://www.iso.org/standard/77304.html"),
    Referencia("ISO/IEC 27001", "Seguridad de la información.", "https://www.iso.org/standard/27001"),
    Referencia("ISO/IEC 27701", "Gestión de la privacidad.", "https://www.iso.org/standard/27701"),
    Referencia(
        "NIST AI RMF",
        "Gestión de riesgos y confianza en IA mediante Govern, Map, Measure y Manage.",
        "https://airc.nist.gov/airmf-resources/airmf/5-sec-core/",
    ),
    Referencia(
        "NIST Cybersecurity Framework", "Gestión de la ciberseguridad.", "https://www.nist.gov/cyberframework"
    ),
    Referencia(
        "OWASP GenAI Security Project",
        "Seguridad de aplicaciones generativas y agénticas.",
        "https://genai.owasp.org/",
    ),
    Referencia("COBIT", "Gobierno de la tecnología.", "https://www.isaca.org/resources/cobit"),
    Referencia("ITIL", "Gestión de servicios tecnológicos.", "https://www.peoplecert.org/"),
    Referencia(
        "RGPD · Reglamento (UE) 2016/679",
        "Protección de datos personales cuando sea aplicable.",
        "https://eur-lex.europa.eu/eli/reg/2016/679/oj",
    ),
    Referencia(
        "Reglamento de IA de la UE · Reglamento (UE) 2024/1689",
        "Regulación de la IA cuando resulte aplicable.",
        "https://eur-lex.europa.eu/eli/reg/2024/1689/oj",
    ),
    Referencia(
        "Chile · Ley 21.719",
        "Protección de datos personales. Revisa la vigencia en el texto oficial.",
        "https://www.bcn.cl/leychile/navegar?i=1209272",
    ),
)

TOTALES = {
    "pilares": len(PILARES),
    "documentos": len(DOCUMENTOS),
    "plantillas": len(PLANTILLAS),
    "registros": len(REGISTROS),
    "instrumentos": len(DOCUMENTOS) + len(PLANTILLAS) + len(REGISTROS),
}


def pilar_por_slug(slug: str) -> Pilar | None:
    return next((p for p in PILARES if p.slug == slug), None)


def relacionados(pilar: Pilar) -> tuple[tuple[Plantilla, ...], tuple[Registro, ...]]:
    """Plantillas y registros de la misma etapa de construcción que los documentos del pilar."""
    etapas = {d.etapa for d in pilar.documentos}
    return (
        tuple(t for t in PLANTILLAS if t.etapa in etapas),
        tuple(r for r in REGISTROS if r.etapa in etapas),
    )


SECCIONES = {
    "plantillas": "plantillas/",
    "registros": "registros/",
    "ciclo": "ciclo/",
    "estructura": "estructura/",
    "referencias": "referencias/",
}


def rutas_idioma() -> tuple[str, ...]:
    return (RUTA, *(p.url for p in PILARES), *(RUTA + s for s in SECCIONES.values()))


def rutas() -> tuple[str, ...]:
    """Rutas públicas de BEAIF en español e inglés para sitemap, pruebas y llms.txt."""
    from apps.beaif import content_en

    return (*rutas_idioma(), *content_en.rutas_idioma())


def todos_los_descargables():
    return (GUIA, *DOCUMENTOS, *PLANTILLAS, *REGISTROS)


TEXTOS: dict[str, str] = {
    "lang": "es",
    "inicio": "Inicio",
    "volver": "← BEAIF",
    "pilar": "Pilar",
    "etapa": "Etapa",
    "aviso_aria": "Aviso de independencia",
    "licencia_antes": "Documentos bajo licencia",
    "licencia_despues": ". Puedes adaptarlos y compartirlos citando a BLANDSKRON SpA.",
    "nota_idioma": "",
    # Portada
    "eyebrow": "Liderazgo en IA · BEAIF",
    "descargar_guia": "Descargar la guía del framework",
    "ver_pilares": "Ver los pilares",
    "agnostico_eyebrow": "Un marco agnóstico",
    "agnostico_h2": "Implementar IA es una decisión de organización, no solo de tecnología.",
    "agnostico_p1": (
        "Incorporar herramientas, desarrollar agentes o automatizar procesos no basta. Una estrategia de IA "
        "identifica oportunidades, gestiona riesgos, asigna responsabilidades, desarrolla capacidades en las "
        "personas y mide el valor que genera."
    ),
    "agnostico_p2": (
        "BEAIF reúne esas decisiones en documentos transversales que puedes reutilizar en cada iniciativa, "
        "sin partir de cero. Es independiente de:"
    ),
    "pilares_eyebrow": "Ocho pilares",
    "pilares_h2": f"{TOTALES['documentos']} documentos corporativos en {TOTALES['pilares']} pilares.",
    "documentos_n": "documentos",
    "cifras_aria": "El framework en cifras",
    "cifra_pilares": "Pilares",
    "cifra_documentos": "Documentos",
    "cifra_plantillas": "Plantillas",
    "cifra_registros": "Registros",
    "cifra_instrumentos": "Instrumentos",
    "openai_eyebrow": "Cinco principios de liderazgo",
    "openai_h2": "Cubre los principios de la guía de liderazgo de OpenAI.",
    "openai_antes": "La guía",
    "openai_despues": "propone cinco principios para liderar la adopción de IA. Así los aborda BEAIF:",
    "ciclo_eyebrow": "Ciclo de implementación",
    "ciclo_h2": "Diez pasos que se repiten mientras la organización usa IA.",
    "ciclo_enlace": "Ver el ciclo y el orden de construcción",
    "principios_eyebrow": "Principios de BEAIF",
    "principios_h2": "Diseñado para servir a cualquier organización.",
    "principios_nota": (
        f"Los {TOTALES['instrumentos']} instrumentos son un catálogo, no una obligación. Una empresa "
        "pequeña puede consolidar varios en un solo documento; una organización grande puede necesitarlos "
        "por separado."
    ),
    "contacto_h2": "Te ayudamos a adaptar BEAIF a tu organización.",
    "contacto_p": (
        "La primera reunión dura 30 minutos. Revisamos tu punto de partida y te proponemos por dónde empezar."
    ),
    "contacto_boton": "Agenda una reunión",
    # Pilar
    "responsables": "Responsables:",
    "documentos_h2": "Documentos corporativos",
    "aborda": "Qué aborda",
    "relacionados_h2": "Plantillas y registros de la misma etapa",
    "paginacion_aria": "Pilares",
    # Ciclo
    "pasos_h2": "Diez pasos permanentes",
    "pasos_p": (
        "Todos los documentos respaldan un mismo ciclo. Al terminar el paso 10, la organización vuelve a "
        "diagnosticar con lo aprendido."
    ),
    "etapas_h2": "Cuatro etapas para construir la documentación",
    "etapas_p": (
        f"No recomendamos redactar los {TOTALES['pilares']} pilares al mismo tiempo. Cada etapa suma ocho "
        "documentos y deja a la organización en un punto estable."
    ),
    "acumulados": f"de {TOTALES['documentos']} documentos acumulados",
    # Estructura
    "estructura_p": (
        "Todos los documentos comparten esta base para que se lean y se mantengan de la misma forma. Cada "
        "uno la adapta a su naturaleza: una política, una metodología y un estándar técnico cumplen "
        "funciones distintas y no necesitan la misma profundidad en cada sección."
    ),
    "estructura_nota": (
        "Los campos que debe completar tu organización (nombre, responsables, fechas y aprobaciones) "
        "aparecen como líneas para completar, nunca como texto entre corchetes."
    ),
    # Referencias
    "referencias_p": (
        "BEAIF no depende de un solo proveedor. Usamos estas referencias para contrastar cada documento. "
        "Consultamos las fuentes en diciembre de 2026; revisa siempre la versión vigente antes de aplicarlas."
    ),
    "referencias_h2": "Sobre el uso de estas referencias",
    "referencias_p2": (
        "Seguir un estándar como referencia no equivale a certificarse. ISO no certifica organizaciones: lo "
        "hacen entidades independientes acreditadas. Los principios de OpenAI se citan por su nombre; las "
        "descripciones de esta página son nuestras."
    ),
}

PAGINAS: dict[str, tuple[str, str]] = {
    "plantillas": (
        "Plantillas",
        "Veinte plantillas para aplicar el framework de forma consistente en cada iniciativa de IA.",
    ),
    "registros": (
        "Registros",
        "Quince registros permanentes para mantener visibilidad sobre la IA en tu organización.",
    ),
    "ciclo": (
        "Ciclo de implementación",
        "Diez pasos permanentes para implementar IA y cuatro etapas para construir la documentación.",
    ),
    "estructura": (
        "Estructura de cada documento",
        "Las veinte secciones que comparten los documentos del framework.",
    ),
    "referencias": ("Referencias", "Estándares y marcos internacionales que complementan BEAIF."),
}

ENTRADAS: dict[str, str] = {
    "plantillas": (
        "Los documentos corporativos definen cómo actúa la organización. Las plantillas aplican esas "
        "definiciones a cada iniciativa, siempre con la misma estructura."
    ),
    "registros": (
        "Los registros se mantienen vivos mientras la organización usa IA. Puedes llevarlos en una "
        "planilla, una plataforma de gobierno, una base de datos o una aplicación interna."
    ),
}

DESCRIPCION = (
    "Marco abierto de BLANDSKRON SpA para la estrategia, gobernanza, implementación, adopción y "
    "mejora continua de la inteligencia artificial en las organizaciones."
)

ESPECIAL: dict = {
    "nav": ("Plantillas", "Registros", "Ciclo", "Referencias"),
    "cta": "Conversemos",
    "columnas": ("Framework", "Recursos", "Legal"),
    "enlaces": {
        "pilares": "Pilares",
        "ciclo": "Ciclo",
        "estructura": "Estructura",
        "plantillas": "Plantillas",
        "registros": "Registros",
        "referencias": "Referencias",
        "licencia": "Licencia",
        "privacidad": "Privacidad",
        "terminos": "Términos",
    },
    "pie": "{nombre} es un marco abierto de BLANDSKRON SpA bajo licencia {licencia}.",
    "idioma": ("en", "English"),
}
