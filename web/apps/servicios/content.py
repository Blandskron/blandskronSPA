"""Contenido estructurado de blandskron.cl (BLANDSKRON SpA).

Catálogo oficial de las 8 líneas de solución, arquitectura Agente + RAG, industrias,
modelos de prestación TI, plataformas de Blandskron Lab, certificaciones e insights.
"""

from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Tipos
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Etapa:
    titulo: str
    texto: str


@dataclass(frozen=True)
class Pregunta:
    pregunta: str
    respuesta: str


@dataclass(frozen=True)
class Servicio:
    numero: str
    slug: str
    clave: str
    nombre: str
    resumen: str
    etiquetas: tuple[str, ...]
    titulo_seo: str
    descripcion_seo: str
    intro: str
    alcance: tuple[str, ...]
    entregables: tuple[str, ...]
    preguntas: tuple[Pregunta, ...]

    @property
    def url(self) -> str:
        return f"/servicios/{self.slug}/"

    @property
    def url_contacto(self) -> str:
        return f"/contacto/?necesidad={self.clave}"


@dataclass(frozen=True)
class PasoPipeline:
    icono: str
    titulo: str
    texto: str


@dataclass(frozen=True)
class Metrica:
    valor: str
    texto: str


@dataclass(frozen=True)
class Pilar:
    etiqueta: str
    titulo: str
    puntos: tuple[str, ...]
    destacado: bool = False


@dataclass(frozen=True)
class CasoUso:
    titulo: str
    texto: str


@dataclass(frozen=True)
class Industria:
    slug: str
    nombre: str
    titular: str
    usos: tuple[CasoUso, ...]


@dataclass(frozen=True)
class ModeloServicio:
    icono: str
    nombre: str
    texto: str
    ideal: str


@dataclass(frozen=True)
class Plataforma:
    nombre: str
    categoria: str
    estado: str
    resumen: str
    url: str
    cta: str = "Ver en GitHub"
    destacada: bool = False
    marca: bool = False
    en_portada: bool = True


@dataclass(frozen=True)
class Certificacion:
    nombre: str
    emisor: str


@dataclass(frozen=True)
class Insight:
    tipo: str
    tema: str
    titulo: str
    texto: str
    archivo: str
    cta: str = "Descargar guía gratuita"

    @property
    def ruta_estatica(self) -> str:
        return f"guias/{self.archivo}"


@dataclass(frozen=True)
class Valor:
    titulo: str
    texto: str


# ---------------------------------------------------------------------------
# Hero
# ---------------------------------------------------------------------------

FRASES_ROTATIVAS: tuple[str, ...] = (
    "Agentes de IA que ejecutan tareas reales",
    "RAG sobre el conocimiento de tu empresa",
    "Automatización inteligente de punta a punta",
    "Servicios TI gestionados con niveles acordados",
)

PIPELINE_PASOS: tuple[PasoPipeline, ...] = (
    PasoPipeline("documento", "Fuentes corporativas", "Documentos, ERP, CRM, correos y bases de datos"),
    PasoPipeline("capas", "Indexación y permisos", "Embeddings, metadatos y control de acceso por rol"),
    PasoPipeline(
        "buscar", "Recuperación aumentada (RAG)", "Búsqueda híbrida y respuestas con fuentes citadas"
    ),
    PasoPipeline(
        "agente", "Agente con herramientas", "Ejecuta acciones vía API y MCP, con aprobación humana"
    ),
    PasoPipeline("rayo", "Resultado operativo", "Tareas resueltas, trazadas y medidas"),
)

HERO_METRICAS: tuple[Metrica, ...] = (
    Metrica("8", "líneas de solución, de la estrategia a la operación"),
    Metrica("7", "plataformas y frameworks propios: Agnara y el ecosistema Kron"),
    Metrica("1.0.4", "versión de Agnara publicada en PyPI como código abierto"),
    Metrica("CL", "Santiago de Chile, con cobertura remota nacional"),
)

# ---------------------------------------------------------------------------
# IA agéntica
# ---------------------------------------------------------------------------

PILARES_IA: tuple[Pilar, ...] = (
    Pilar(
        "Conocimiento · RAG",
        "Responde con tus datos.",
        (
            "Ingesta de documentos, OCR y fuentes estructuradas",
            "Búsqueda híbrida con respuestas citadas",
            "Permisos heredados de tus sistemas",
        ),
    ),
    Pilar(
        "Acción · Agentes",
        "Ejecuta, no solo conversa.",
        (
            "Herramientas conectadas por API y MCP",
            "Flujos multi-paso con reintentos seguros",
            "Aprobación humana en decisiones sensibles",
        ),
    ),
    Pilar(
        "Control · Gobierno de IA",
        "Medible y auditable.",
        (
            "Evaluación con casos reales antes de producción",
            "Registro de consultas, costos y decisiones",
            "Tus datos no se usan para entrenar modelos",
        ),
        destacado=True,
    ),
)

CICLO_VIDA_IA: tuple[Etapa, ...] = (
    Etapa("Descubrir", "Priorizamos casos de uso por impacto y factibilidad."),
    Etapa("Prototipar", "Prueba de concepto con datos reales en semanas."),
    Etapa("Evaluar", "Métricas de precisión, costo y riesgo acordadas contigo."),
    Etapa("Escalar", "Integración, seguridad y despliegue a producción."),
    Etapa("Operar", "Monitoreo, mejora continua y soporte gestionado."),
)

# ---------------------------------------------------------------------------
# Las 8 soluciones
# ---------------------------------------------------------------------------

_PREGUNTA_INICIO = Pregunta(
    "¿Cómo empezamos?",
    "Con una primera reunión de 30 minutos: revisamos tu caso, identificamos oportunidades "
    "y te proponemos un siguiente paso concreto.",
)
_PREGUNTA_MODELO = Pregunta(
    "¿Puedo contratar esta solución por separado?",
    "Sí. Cada solución se puede contratar por separado o combinarse en un programa de "
    "transformación, como proyecto llave en mano, equipo dedicado o servicio gestionado.",
)

SERVICIOS: tuple[Servicio, ...] = (
    Servicio(
        numero="01",
        slug="ia-generativa-y-agentes",
        clave="agentes_ia",
        nombre="IA generativa y agentes",
        resumen=(
            "Agentes que razonan, consultan sistemas y ejecutan tareas de negocio con "
            "supervisión humana y trazabilidad completa."
        ),
        etiquetas=("Agentes", "MCP", "Copilotos"),
        titulo_seo="IA generativa y agentes de IA para empresas | BLANDSKRON SpA",
        descripcion_seo=(
            "Diseñamos, construimos y operamos agentes de IA que consultan tus sistemas y "
            "ejecutan tareas de negocio con supervisión humana y trazabilidad completa."
        ),
        intro=(
            "Un agente útil necesita tres cosas: acceso al conocimiento correcto, permiso para "
            "actuar sobre tus sistemas y reglas claras de supervisión. Las diseñamos juntas "
            "desde el primer día."
        ),
        alcance=(
            "Herramientas conectadas por API y MCP",
            "Flujos multi-paso con reintentos seguros",
            "Aprobación humana en decisiones sensibles",
            "Registro de consultas, costos y decisiones",
        ),
        entregables=(
            "Casos de uso priorizados por impacto y factibilidad",
            "Prueba de concepto con datos reales",
            "Métricas de precisión, costo y riesgo acordadas contigo",
            "Agente desplegado en producción con monitoreo",
        ),
        preguntas=(
            Pregunta(
                "¿Mis datos se usan para entrenar modelos?",
                "No. Tus datos no se usan para entrenar modelos y cada consulta queda registrada.",
            ),
            Pregunta(
                "¿El agente actúa sin supervisión?",
                "Definimos contigo qué decisiones requieren aprobación humana. Las acciones "
                "sensibles siempre pasan por una persona.",
            ),
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="02",
        slug="rag-y-conocimiento-corporativo",
        clave="rag",
        nombre="RAG y conocimiento corporativo",
        resumen=(
            "Convierte manuales, contratos y procedimientos en respuestas precisas, con fuentes "
            "citadas y permisos por usuario."
        ),
        etiquetas=("RAG", "Búsqueda semántica", "Embeddings"),
        titulo_seo="RAG y conocimiento corporativo con IA | BLANDSKRON SpA",
        descripcion_seo=(
            "Soluciones RAG que convierten manuales, contratos y procedimientos en respuestas "
            "precisas, con fuentes citadas y permisos por usuario."
        ),
        intro=(
            "La recuperación aumentada (RAG) permite que un modelo de IA responda con la "
            "información de tu empresa, citando las fuentes y respetando quién puede ver qué."
        ),
        alcance=(
            "Ingesta de documentos, OCR y fuentes estructuradas",
            "Búsqueda híbrida con respuestas citadas",
            "Permisos heredados de tus sistemas",
            "Evaluación con casos reales antes de producción",
        ),
        entregables=(
            "Inventario de fuentes y reglas de acceso",
            "Índice de conocimiento con metadatos y permisos",
            "Asistente con respuestas citadas",
            "Informe de evaluación de precisión",
        ),
        preguntas=(
            Pregunta(
                "¿Qué tipo de documentos se pueden usar?",
                "Documentos, ERP, CRM, correos y bases de datos. Los documentos escaneados se "
                "procesan con OCR.",
            ),
            Pregunta(
                "¿Cómo sé si una respuesta es correcta?",
                "Cada respuesta cita sus fuentes y medimos la precisión con casos reales de tu "
                "operación antes de pasar a producción.",
            ),
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="03",
        slug="automatizacion-inteligente",
        clave="automatizacion",
        nombre="Automatización inteligente",
        resumen=(
            "Orquestamos procesos de punta a punta combinando APIs, flujos, IA y agentes. Menos "
            "digitación, menos errores y cada paso registrado."
        ),
        etiquetas=("Hiperautomatización", "APIs", "WhatsApp"),
        titulo_seo="Automatización inteligente de procesos | BLANDSKRON SpA",
        descripcion_seo=(
            "Orquestamos procesos de punta a punta combinando APIs, flujos, IA y agentes: menos "
            "digitación, menos errores y cada paso registrado."
        ),
        intro=(
            "Automatizamos procesos completos, no tareas aisladas: integramos tus sistemas, "
            "incorporamos IA donde aporta y dejamos registro de cada paso."
        ),
        alcance=(
            "Integración de sistemas por API",
            "Procesamiento inteligente de documentos",
            "Flujos con aprobación humana",
            "Canales como WhatsApp Business API",
        ),
        entregables=(
            "Mapa del proceso actual y oportunidades",
            "Flujo automatizado en producción",
            "Registro y trazabilidad de cada paso",
            "Indicadores de operación acordados contigo",
        ),
        preguntas=(
            Pregunta(
                "¿Necesito cambiar mis sistemas actuales?",
                "No necesariamente. Partimos de los sistemas que ya usas y los conectamos por API.",
            ),
            _PREGUNTA_MODELO,
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="04",
        slug="ingenieria-de-software",
        clave="software",
        nombre="Ingeniería de software",
        resumen=(
            "Aplicaciones web, plataformas y APIs a medida, y modernización de sistemas heredados "
            "hacia arquitecturas mantenibles."
        ),
        etiquetas=("Python", "Django", "FastAPI"),
        titulo_seo="Ingeniería de software a medida en Chile | BLANDSKRON SpA",
        descripcion_seo=(
            "Aplicaciones web, plataformas y APIs a medida, y modernización de sistemas heredados "
            "hacia arquitecturas mantenibles."
        ),
        intro=(
            "Construimos software a medida con Python, Django y FastAPI, y modernizamos sistemas "
            "heredados hacia arquitecturas que tu equipo pueda mantener."
        ),
        alcance=(
            "Aplicaciones web y plataformas",
            "APIs e integraciones",
            "Modernización de sistemas heredados",
            "Seguridad desde el diseño",
        ),
        entregables=(
            "Arquitectura y plan de trabajo",
            "Código fuente documentado y con pruebas",
            "Despliegue a producción",
            "Traspaso de conocimiento a tu equipo",
        ),
        preguntas=(
            Pregunta(
                "¿Con qué tecnologías trabajan?",
                "Principalmente Python, Django, FastAPI y PostgreSQL, además de React y Angular "
                "en el frontend.",
            ),
            _PREGUNTA_MODELO,
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="05",
        slug="datos-y-analitica",
        clave="datos",
        nombre="Datos y analítica",
        resumen=(
            "Pipelines, modelos de datos y tableros que preparan a tu organización para decidir "
            "con información confiable y para escalar la IA."
        ),
        etiquetas=("Data pipelines", "PostgreSQL", "BI"),
        titulo_seo="Datos y analítica para empresas | BLANDSKRON SpA",
        descripcion_seo=(
            "Pipelines, modelos de datos y tableros para decidir con información confiable y "
            "preparar a tu organización para escalar la IA."
        ),
        intro=(
            "La IA es tan buena como los datos que la alimentan. Ordenamos, integramos y "
            "publicamos tus datos para que puedas decidir con información confiable."
        ),
        alcance=(
            "Pipelines de datos",
            "Modelos de datos en PostgreSQL",
            "Tableros e indicadores (BI)",
            "Calidad y gobierno de datos",
        ),
        entregables=(
            "Diagnóstico de fuentes de datos",
            "Pipelines automatizados",
            "Tableros con indicadores acordados",
            "Documentación del modelo de datos",
        ),
        preguntas=(
            Pregunta(
                "¿Esto es necesario antes de usar IA?",
                "Depende de tus datos. En el diagnóstico revisamos si están listos o qué "
                "necesitan para escalar la IA.",
            ),
            _PREGUNTA_MODELO,
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="06",
        slug="ciberseguridad-y-gobierno-de-ia",
        clave="ciberseguridad",
        nombre="Ciberseguridad y gobierno de IA",
        resumen=(
            "Seguridad desde el diseño, hardening, gestión de accesos y marcos de uso responsable "
            "de IA alineados con la normativa vigente."
        ),
        etiquetas=("DevSecOps", "AI Governance", "Hardening"),
        titulo_seo="Ciberseguridad y gobierno de IA | BLANDSKRON SpA",
        descripcion_seo=(
            "Seguridad desde el diseño, hardening, gestión de accesos y marcos de uso responsable "
            "de IA alineados con la normativa vigente."
        ),
        intro=(
            "Incorporamos la seguridad desde el diseño y definimos reglas claras para el uso "
            "responsable de la IA en tu organización, alineadas con la normativa vigente."
        ),
        alcance=(
            "Hardening de sistemas críticos",
            "Gestión de accesos y permisos",
            "Prácticas DevSecOps",
            "Marcos de uso responsable de IA",
        ),
        entregables=(
            "Diagnóstico de seguridad",
            "Plan de remediación priorizado",
            "Políticas de uso de IA",
            "Registro y auditoría de decisiones de IA",
        ),
        preguntas=(
            Pregunta(
                "¿Entregan asesoría legal?",
                "No. Trabajamos los aspectos técnicos y de gobierno de IA alineados con la "
                "normativa vigente; la interpretación legal corresponde a tus asesores.",
            ),
            _PREGUNTA_MODELO,
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="07",
        slug="cloud-y-devops",
        clave="servicios_ti",
        nombre="Cloud y DevOps",
        resumen=(
            "Infraestructura en la nube, contenedores, integración y despliegue continuo para "
            "operar con disponibilidad y costos controlados."
        ),
        etiquetas=("AWS", "Azure", "Docker"),
        titulo_seo="Cloud y DevOps para empresas | BLANDSKRON SpA",
        descripcion_seo=(
            "Infraestructura en la nube, contenedores, integración y despliegue continuo para "
            "operar con disponibilidad y costos controlados."
        ),
        intro=(
            "Diseñamos y operamos infraestructura en la nube con contenedores y despliegue "
            "continuo, para que tus aplicaciones y agentes funcionen con disponibilidad y costos "
            "controlados."
        ),
        alcance=(
            "Infraestructura en AWS y Azure",
            "Contenedores con Docker",
            "Integración y despliegue continuo",
            "Monitoreo y operación",
        ),
        entregables=(
            "Arquitectura de infraestructura",
            "Pipelines de integración y despliegue",
            "Monitoreo y alertas",
            "Operación con niveles de servicio acordados",
        ),
        preguntas=(
            Pregunta(
                "¿Pueden operar mi infraestructura de forma continua?",
                "Sí, mediante servicios gestionados: operamos, monitoreamos y mejoramos tu "
                "infraestructura con niveles de servicio acordados.",
            ),
            _PREGUNTA_MODELO,
            _PREGUNTA_INICIO,
        ),
    ),
    Servicio(
        numero="08",
        slug="consultoria-y-formacion",
        clave="consultoria",
        nombre="Consultoría y formación",
        resumen=(
            "Hojas de ruta de IA, evaluación de proveedores y programas de formación aplicada "
            "para que tus equipos adopten la tecnología."
        ),
        etiquetas=("Estrategia IA", "Talleres", "Upskilling"),
        titulo_seo="Consultoría y formación en IA | BLANDSKRON SpA",
        descripcion_seo=(
            "Hojas de ruta de IA, evaluación de proveedores y programas de formación aplicada "
            "para que tus equipos adopten la tecnología."
        ),
        intro=(
            "Te ayudamos a definir prioridades antes de invertir y a preparar a tu gente, con "
            "diagnóstico tecnológico, hoja de ruta de IA y formación aplicada."
        ),
        alcance=(
            "Diagnóstico tecnológico",
            "Hoja de ruta de IA",
            "Evaluación de proveedores",
            "Talleres y programas de formación",
        ),
        entregables=(
            "Diagnóstico y casos de uso priorizados",
            "Hoja de ruta de IA",
            "Programa de formación para equipos técnicos y de negocio",
            "Recomendaciones de proveedores y arquitectura",
        ),
        preguntas=(
            Pregunta(
                "¿Para quién es la formación?",
                "Para equipos técnicos y de negocio. Adaptamos el programa a los objetivos de cada área.",
            ),
            _PREGUNTA_MODELO,
            _PREGUNTA_INICIO,
        ),
    ),
)

SERVICIOS_POR_SLUG: dict[str, Servicio] = {s.slug: s for s in SERVICIOS}

# ---------------------------------------------------------------------------
# Industrias
# ---------------------------------------------------------------------------

INDUSTRIAS: tuple[Industria, ...] = (
    Industria(
        "retail",
        "Retail y consumo",
        "Más ventas con menos fricción operativa.",
        (
            CasoUso(
                "Atención 24/7 con agentes",
                "Respuestas sobre stock, despachos y devoluciones conectadas a tus sistemas.",
            ),
            CasoUso(
                "Pronóstico de demanda", "Modelos que anticipan quiebres de stock por tienda y temporada."
            ),
            CasoUso(
                "Ventas por WhatsApp",
                "Catálogo, cotización y seguimiento automatizados con aprobación humana.",
            ),
            CasoUso("Fichas de producto con IA", "Generación y control de calidad de contenido a escala."),
        ),
    ),
    Industria(
        "financieros",
        "Servicios financieros",
        "Eficiencia con cumplimiento desde el diseño.",
        (
            CasoUso(
                "Análisis documental",
                "Extracción y validación de antecedentes para evaluaciones y onboarding.",
            ),
            CasoUso(
                "Asistente normativo con RAG",
                "Consultas sobre políticas y regulación con fuentes citadas.",
            ),
            CasoUso("Conciliaciones automáticas", "Cruce de transacciones y alertas de diferencias."),
            CasoUso(
                "Gobierno de IA",
                "Trazabilidad, permisos y auditoría de cada respuesta del modelo.",
            ),
        ),
    ),
    Industria(
        "salud",
        "Salud",
        "Más tiempo para las personas, menos para el papeleo.",
        (
            CasoUso("Gestión de agenda", "Confirmaciones, reagendamientos y recordatorios automatizados."),
            CasoUso(
                "Conocimiento clínico interno",
                "Protocolos y procedimientos consultables por los equipos.",
            ),
            CasoUso(
                "Procesamiento de documentos",
                "Órdenes, licencias y formularios digitalizados e integrados.",
            ),
            CasoUso(
                "Protección de datos",
                "Controles de acceso y anonimización de información sensible.",
            ),
        ),
    ),
    Industria(
        "educacion",
        "Educación",
        "Aprendizaje personalizado y gestión eficiente.",
        (
            CasoUso("Tutores de IA", "Asistentes que acompañan a estudiantes con el material del curso."),
            CasoUso(
                "Rutas de aprendizaje",
                "Planes adaptativos según objetivos y avance de cada estudiante.",
            ),
            CasoUso(
                "Automatización académica",
                "Matrículas, certificados y comunicaciones sin trabajo manual.",
            ),
            CasoUso("Formación docente en IA", "Programas prácticos para adoptar la IA en el aula."),
        ),
    ),
    Industria(
        "mineria",
        "Minería y energía",
        "Conocimiento operativo disponible en terreno.",
        (
            CasoUso(
                "Asistente de mantenimiento",
                "Manuales técnicos y procedimientos consultables desde terreno.",
            ),
            CasoUso(
                "Gestión de contratistas",
                "Documentación, acreditaciones y vencimientos automatizados.",
            ),
            CasoUso(
                "Reportabilidad automática",
                "Consolidación de datos operacionales en informes periódicos.",
            ),
            CasoUso(
                "Seguridad de la información",
                "Hardening y control de accesos en sistemas críticos.",
            ),
        ),
    ),
    Industria(
        "publico",
        "Sector público",
        "Servicios más ágiles y transparentes.",
        (
            CasoUso(
                "Atención ciudadana",
                "Asistentes que responden sobre trámites con información oficial.",
            ),
            CasoUso("Gestión documental", "Búsqueda inteligente en expedientes y normativas."),
            CasoUso(
                "Automatización de trámites",
                "Flujos digitales con trazabilidad de punta a punta.",
            ),
            CasoUso(
                "Capacitación",
                "Programas de formación en IA responsable para funcionarios.",
            ),
        ),
    ),
)

# ---------------------------------------------------------------------------
# Modelos de prestación TI
# ---------------------------------------------------------------------------

MODELOS_SERVICIO: tuple[ModeloServicio, ...] = (
    ModeloServicio(
        "caja",
        "Proyecto llave en mano",
        "Alcance, plazo y entregables definidos. Nos hacemos cargo del diseño, la construcción "
        "y la puesta en marcha.",
        "Nuevas plataformas, pilotos de IA y automatizaciones puntuales.",
    ),
    ModeloServicio(
        "equipo",
        "Equipo dedicado",
        "Especialistas en IA, desarrollo y datos que se integran a tu equipo con tus "
        "herramientas y tu ritmo.",
        "Roadmaps de producto y demanda continua de desarrollo.",
    ),
    ModeloServicio(
        "engranaje",
        "Servicios gestionados",
        "Operamos, monitoreamos y mejoramos tus aplicaciones, agentes e infraestructura con "
        "niveles de servicio acordados.",
        "Soporte, mantención evolutiva y operación de IA en producción.",
    ),
    ModeloServicio(
        "brujula",
        "Consultoría y formación",
        "Diagnóstico tecnológico, hoja de ruta de IA y programas de formación para equipos "
        "técnicos y de negocio.",
        "Definir prioridades antes de invertir y preparar a tu gente.",
    ),
)

# ---------------------------------------------------------------------------
# Blandskron Lab
# ---------------------------------------------------------------------------

PLATAFORMAS_PROPIAS: tuple[Plataforma, ...] = (
    Plataforma(
        nombre="Agnara",
        categoria="Framework Python · Open source",
        estado="Publicado 1.0.4",
        resumen=(
            "Define una capacidad de negocio una sola vez y expónla tanto a aplicaciones web por "
            "HTTP como a agentes de IA por MCP. Una misma lógica de dominio, múltiples interfaces."
        ),
        url="https://github.com/Blandskron/agnara",
        destacada=True,
        marca=True,
    ),
    Plataforma(
        nombre="KronDocs",
        categoria="Inteligencia documental · RAG",
        estado="Demo documentada",
        resumen=(
            "Plataforma de búsqueda documental con ingesta, OCR, búsqueda híbrida y respuestas "
            "asistidas por IA con referencias a las fuentes."
        ),
        url="https://github.com/Blandskron/KronDocs",
        destacada=True,
    ),
    Plataforma(
        nombre="KronFlow",
        categoria="CRM · Automatización",
        estado="Community",
        resumen="Bandeja de WhatsApp, oportunidades y asistencia de IA con aprobación humana.",
        url="/kronflow",
        cta="Conoce KronFlow",
    ),
    Plataforma(
        nombre="KronShield",
        categoria="Ciberseguridad",
        estado="Piloto",
        resumen="Gobierno de autorizaciones, alcance y evidencias para revisiones defensivas.",
        url="https://github.com/Blandskron/KronShield",
    ),
    Plataforma(
        nombre="KronForge",
        categoria="Herramientas para agentes",
        estado="Publicado 3.5.0",
        resumen="Biblioteca de herramientas y protocolos para construir agentes de IA.",
        url="https://blandskron.github.io/KronForge/",
        cta="Explorar",
    ),
    Plataforma(
        nombre="KronLearn",
        categoria="Aprendizaje adaptativo",
        estado="En desarrollo",
        resumen=(
            "Rutas de aprendizaje y evaluaciones adaptativas con asistencia de inteligencia "
            "artificial, separando currículo, práctica y evaluación."
        ),
        url="https://github.com/Blandskron/KronLearn",
        en_portada=False,
    ),
    Plataforma(
        nombre="KronPlan",
        categoria="Estimación ágil",
        estado="Historial 1.0.1",
        resumen=(
            "Espacio de estimación colaborativa en tiempo real para equipos ágiles, con revelado "
            "de votos por facilitación sobre Django, Channels y Redis."
        ),
        url="/kronplan",
        cta="Conoce KronPlan",
        en_portada=False,
    ),
)

PLATAFORMAS_PORTADA: tuple[Plataforma, ...] = tuple(p for p in PLATAFORMAS_PROPIAS if p.en_portada)

# ---------------------------------------------------------------------------
# Confianza, insights y talento
# ---------------------------------------------------------------------------

CERTIFICACIONES: tuple[Certificacion, ...] = (
    Certificacion("Generative AI", "CertiProf"),
    Certificacion("AI Governance", "CertiProf"),
    Certificacion("AgentOps", "CertiProf"),
    Certificacion("Prompt Engineering Foundation", "CertiProf"),
    Certificacion("Scrum Master · Scrum Advanced", "CertiProf"),
    Certificacion("Marco web Django", "Meta · Coursera"),
    Certificacion("AWS Cloud Practitioner (ruta)", "Platzi"),
    Certificacion("Azure AZ-900 (ruta)", "Platzi"),
)

TECNOLOGIAS_MARQUEE: tuple[str, ...] = (
    "Python",
    "Django",
    "FastAPI",
    "PostgreSQL",
    "Docker",
    "AWS",
    "Azure",
    "Model Context Protocol",
    "React",
    "Angular",
    "Redis",
    "WhatsApp Business API",
)

INSIGHTS: tuple[Insight, ...] = (
    Insight(
        "Guía en PDF",
        "IA agéntica",
        "Agentes de IA en tu empresa: qué son, qué beneficios aportan y dónde usarlos",
        "Usos por área, criterios para elegir el primer caso y cinco decisiones antes de pasar a producción.",
        "guia-agentes-ia-empresa.pdf",
    ),
    Insight(
        "Guía en PDF",
        "RAG",
        "RAG: cómo aprovechar el conocimiento interno de tu organización",
        "Qué es, cómo preparar tus documentos y cómo medir si las respuestas son correctas.",
        "guia-rag-conocimiento-interno.pdf",
    ),
    Insight(
        "Guía en PDF",
        "Adopción de IA",
        "Usar IA en tu organización: Claude, Codex, Gemini y Antigravity",
        "Para qué sirve cada herramienta, qué reglas necesitas y cómo mantenerte al día con la IA.",
        "guia-ia-en-tu-organizacion.pdf",
    ),
)

VALORES_TALENTO: tuple[Valor, ...] = (
    Valor("Aprendizaje continuo", "Formación y certificaciones como parte del trabajo."),
    Valor("Código abierto", "Contribuye a Agnara y al ecosistema Kron."),
    Valor("Trabajo híbrido", "Remoto y presencial según cada proyecto."),
    Valor("Impacto real", "Proyectos que llegan a producción."),
)
