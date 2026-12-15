"""Contenido de /cultura/: cultura organizacional, modelo laboral y propuesta para el talento.

Reglas de contenido (AGENTS.md, regla firme 5):
- Este texto describe cómo trabajamos. No fija horarios, jornadas, beneficios ni obligaciones
  contractuales: las condiciones de cada colaboración se acuerdan por escrito.
- Separa lo que ya hacemos (DESARROLLO_HOY) de lo que estamos construyendo (DESARROLLO_FUTURO).
- No publica ofertas laborales ni promete contrataciones.
- No afirma certificaciones ni cumplimientos normativos acreditados por terceros.
"""

from dataclasses import dataclass

from apps.servicios.content import Pilar, Valor


@dataclass(frozen=True)
class Declaracion:
    etiqueta: str
    titulo: str
    texto: str
    destacada: bool = False


@dataclass(frozen=True)
class Enlace:
    texto: str
    url: str
    detalle: str


DECLARACIONES: tuple[Declaracion, ...] = (
    Declaracion(
        "Propósito",
        "Tecnología que funciona.",
        "Que la inteligencia artificial y el software resuelvan problemas reales de personas y "
        "organizaciones, con resultados que se pueden medir y explicar.",
    ),
    Declaracion(
        "Misión",
        "Ingeniería confiable, de punta a punta.",
        "Diseñamos, construimos y operamos sistemas de software e inteligencia artificial seguros, "
        "medibles y mantenibles, junto a los equipos que los van a usar.",
        destacada=True,
    ),
    Declaracion(
        "Visión",
        "Una referencia en IA aplicada desde Chile.",
        "Ser una empresa de ingeniería reconocida por la calidad técnica de su trabajo en "
        "inteligencia artificial aplicada y sistemas agénticos, y por su aporte abierto al ecosistema.",
    ),
)

VALORES: tuple[Valor, ...] = (
    Valor(
        "Innovación e investigación continua",
        "Investigamos antes de recomendar y probamos antes de prometer. Blandskron Lab es nuestro "
        "espacio para experimentar con tecnología propia.",
    ),
    Valor(
        "Ética y responsabilidad tecnológica",
        "Evaluamos el impacto de lo que construimos en las personas, los datos y las decisiones que "
        "automatiza.",
    ),
    Valor(
        "Confianza, autonomía y transparencia",
        "Acordamos objetivos claros y damos autonomía para cumplirlos. Compartimos el avance, los "
        "riesgos y los errores a tiempo.",
    ),
    Valor(
        "Excelencia técnica y profesional",
        "Cuidamos la calidad del código, la arquitectura y la documentación tanto como el resultado.",
    ),
    Valor(
        "Colaboración y trabajo en equipo",
        "Los problemas complejos se resuelven entre disciplinas: ingeniería, datos, diseño y negocio.",
    ),
    Valor(
        "Diversidad, inclusión e igualdad de oportunidades",
        "Valoramos a las personas por lo que aportan, sin distinción de origen, género, edad, "
        "discapacidad, creencias u orientación.",
    ),
    Valor(
        "Aprendizaje y mejora continua",
        "Revisamos lo que hicimos, documentamos lo aprendido y lo aplicamos en el siguiente ciclo.",
    ),
    Valor(
        "Orientación a resultados y generación de valor",
        "Medimos el éxito por el problema resuelto en producción, no por la cantidad de tecnología usada.",
    ),
    Valor(
        "Respeto por las personas y su tiempo",
        "Reuniones con propósito, acuerdos por escrito y espacio para el trabajo concentrado.",
    ),
    Valor(
        "Seguridad y privacidad desde el diseño",
        "Pensamos en permisos, datos personales y amenazas desde la primera decisión técnica.",
    ),
    Valor(
        "Contribución al ecosistema open source",
        "Publicamos herramientas y marcos de trabajo para que otros equipos puedan usarlos, "
        "revisarlos y mejorarlos.",
    ),
)

MODELO_LABORAL: tuple[Valor, ...] = (
    Valor(
        "Remoto y presencial según el proyecto",
        "Combinamos trabajo remoto y presencial según lo que necesita cada proyecto y cada cliente.",
    ),
    Valor(
        "Flexibilidad responsable",
        "Cada persona organiza su tiempo para cumplir los acuerdos del equipo.",
    ),
    Valor(
        "Autonomía y objetivos",
        "Evaluamos el trabajo por objetivos y entregables, no por horas conectadas.",
    ),
    Valor(
        "Comunicación transparente",
        "Las decisiones, prioridades y bloqueos quedan escritos y visibles para el equipo.",
    ),
    Valor(
        "Vida personal y profesional",
        "Buscamos que la carga de trabajo sea sostenible en el tiempo.",
    ),
    Valor(
        "Descanso y desconexión",
        "Respetamos los períodos de descanso: fuera de ellos no se espera respuesta inmediata.",
    ),
    Valor(
        "Presencialidad coordinada",
        "Las actividades presenciales con equipos y clientes se acuerdan con anticipación.",
    ),
    Valor(
        "Herramientas para trabajar distribuidos",
        "Repositorios, tableros, documentación compartida y videollamadas para colaborar desde "
        "cualquier lugar.",
    ),
)

METODOLOGIA: tuple[Pilar, ...] = (
    Pilar(
        "Organización",
        "Cómo nos organizamos",
        (
            "Scrum y Kanban según el tipo de trabajo",
            "Forward Deployed Engineering junto al equipo del cliente",
            "Equipos multidisciplinarios por proyecto",
            "Tareas, prioridades y objetivos visibles para todos",
        ),
    ),
    Pilar(
        "Ingeniería",
        "Cómo construimos",
        (
            "Integración y entrega continua (CI/CD)",
            "Revisión de código y aseguramiento de calidad",
            "DevSecOps y buenas prácticas de ingeniería",
            "Desarrollo asistido por inteligencia artificial, con revisión humana",
        ),
        destacado=True,
    ),
    Pilar(
        "Aprendizaje",
        "Cómo mejoramos",
        (
            "Documentación técnica y transferencia de conocimiento",
            "Experimentación, evaluación y mejora continua",
            "Colaboración directa con clientes y usuarios",
        ),
    ),
)

IA_EN_LA_CULTURA: tuple[Valor, ...] = (
    Valor(
        "Adopción responsable",
        "Elegimos cada herramienta de IA según el riesgo, el dato involucrado y el valor que aporta.",
    ),
    Valor(
        "Agentes y copilotos en el desarrollo",
        "Usamos agentes y copilotos para programar, probar y documentar más rápido.",
    ),
    Valor(
        "Menos trabajo repetitivo",
        "Automatizamos tareas mecánicas para dedicar más tiempo al análisis y al diseño.",
    ),
    Valor(
        "Supervisión humana",
        "Una persona revisa y responde por cada resultado que entregamos, lo haya generado o no una IA.",
    ),
    Valor(
        "Datos protegidos",
        "No compartimos información confidencial de clientes con herramientas no autorizadas.",
    ),
    Valor(
        "Resultados validados",
        "Probamos y verificamos lo que produce la IA antes de usarlo, con pruebas y fuentes.",
    ),
    Valor(
        "Experimentación",
        "Probamos modelos, protocolos y herramientas nuevas en proyectos internos antes de recomendarlos.",
    ),
    Valor(
        "Formación continua",
        "Nos mantenemos al día en herramientas y metodologías emergentes de inteligencia artificial.",
    ),
)

DESARROLLO_HOY: Pilar = Pilar(
    "Lo que ya hacemos",
    "Crecer construyendo.",
    (
        "Aprendizaje continuo con certificaciones en IA generativa, gobernanza de IA y agilidad",
        "Contribuciones open source en Agnara y el ecosistema Kron",
        "Investigación y experimentación aplicada en Blandskron Lab",
        "Transferencia de conocimiento con documentación pública, guías y el framework BEAIF",
        "Proyectos que combinan ingeniería de software, datos e inteligencia artificial",
        "Exploración de rutas de aprendizaje en nube y nuevas tecnologías",
    ),
    destacado=True,
)

DESARROLLO_FUTURO: Pilar = Pilar(
    "Lo que estamos construyendo",
    "Crecer acompañados.",
    (
        "Mentorías y acompañamiento técnico con planes individuales",
        "Un programa para practicantes y talentos emergentes",
        "Charlas, conferencias y hackathons con participación del equipo",
        "Participación activa en comunidades profesionales",
        "Desarrollo de habilidades de liderazgo técnico",
    ),
)

BIENESTAR: Pilar = Pilar(
    "Personas",
    "Bienestar, diversidad e inclusión",
    (
        "Un ambiente de trabajo respetuoso y colaborativo",
        "Igualdad de oportunidades en cada decisión",
        "Tolerancia cero frente a la discriminación y el acoso",
        "Respeto por las diferencias individuales y culturales",
        "Accesibilidad en nuestras herramientas y en lo que publicamos",
        "Cuidado del bienestar físico y mental",
        "Comunicación directa, constructiva y respetuosa",
        "Equilibrio entre las responsabilidades profesionales y personales",
    ),
)

ETICA: Pilar = Pilar(
    "Integridad",
    "Ética y responsabilidad profesional",
    (
        "Integridad en cada compromiso que asumimos",
        "Confidencialidad y protección de la información",
        "Uso responsable de los recursos tecnológicos",
        "Respeto por la propiedad intelectual y las licencias",
        "Transparencia en las relaciones profesionales",
        "Responsabilidad en el uso de la inteligencia artificial",
        "Cumplimiento normativo y buenas prácticas empresariales",
    ),
    destacado=True,
)

PERFILES: tuple[Valor, ...] = (
    Valor(
        "Ingeniería y tecnología",
        "Desarrollo backend y frontend, arquitectura, datos, nube y DevSecOps.",
    ),
    Valor(
        "Inteligencia artificial",
        "Agentes, RAG, evaluación de modelos, MCP y sistemas multiagente.",
    ),
    Valor(
        "Practicantes y talentos emergentes",
        "Personas que están empezando y quieren aprender en proyectos reales.",
    ),
    Valor(
        "Investigación",
        "Perfiles con interés en investigación aplicada y experimentación tecnológica.",
    ),
    Valor(
        "Open source",
        "Personas que quieran contribuir a Agnara, al ecosistema Kron o a BEAIF.",
    ),
    Valor(
        "Innovación tecnológica",
        "Profesionales de otras áreas que quieran llevar la IA a problemas reales.",
    ),
)

ENLACES_ECOSISTEMA: tuple[Enlace, ...] = (
    Enlace("GitHub de Blandskron", "https://github.com/Blandskron", "Repositorios públicos del ecosistema"),
    Enlace("Agnara en PyPI", "https://pypi.org/project/agnara/", "Paquete Python, licencia Apache-2.0"),
    Enlace(
        "Documentación de Agnara",
        "https://blandskron.github.io/agnara/",
        "Guías y referencia del framework",
    ),
    Enlace(
        "KronDesignSystem",
        "https://blandskron.github.io/KronDesignSystem/",
        "Sistema de diseño, licencia MIT en npm",
    ),
    Enlace("KronCode", "/kroncode", "Entorno de desarrollo agéntico local-first"),
    Enlace("BEAIF", "/beaif/", "Framework abierto de IA empresarial, CC BY 4.0"),
)

INDICE: tuple[tuple[str, str], ...] = (
    ("proposito", "Propósito"),
    ("valores", "Valores"),
    ("modelo-laboral", "Modelo laboral"),
    ("metodologia", "Metodología"),
    ("ia", "IA en la cultura"),
    ("desarrollo", "Desarrollo profesional"),
    ("lab", "Lab y open source"),
    ("personas", "Personas y ética"),
    ("talento", "Talento"),
)
