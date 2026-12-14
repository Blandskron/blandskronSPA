"""English version of BLANDSKRON Enterprise AI Framework (BEAIF) pages (decision D-06, option b).

Pages and the framework guide are in English. Documents, templates and registers keep their Spanish
files: English items store the Spanish title in `original` so downloads point to the same files.
"""

from dataclasses import replace

from apps.beaif import content as es
from apps.beaif.content import (
    Documento,
    Etapa,
    Paso,
    Pilar,
    Plantilla,
    Principio,
    Referencia,
    Registro,
)

RUTA = "/en/beaif/"
LICENCIA = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/deed.en")
AVISO_INDEPENDENCIA = (
    "BEAIF is an independent framework by BLANDSKRON SpA. It is not affiliated with or endorsed by "
    "OpenAI, ISO, NIST or any other organization cited. Using it does not grant certifications or "
    "demonstrate regulatory compliance."
)

_PILARES = {
    "01": (
        "strategy-and-leadership",
        "Strategy and leadership",
        "Defines why the organization will adopt artificial intelligence, which goals it pursues and how "
        "it will lead the transformation.",
        "Board, executive management, AI leadership and digital transformation.",
    ),
    "02": (
        "governance-ethics-and-compliance",
        "Governance, ethics and compliance",
        "Sets the rules under which artificial intelligence may be used within the organization.",
        "AI committee, legal, compliance and risk management.",
    ),
    "03": (
        "security-privacy-and-data",
        "Security, privacy and data",
        "Protects the organization's information and assets from the risks associated with artificial "
        "intelligence.",
        "Information security, data protection and data governance.",
    ),
    "04": (
        "architecture-and-technology",
        "Architecture and technology",
        "Sets technology standards that are independent of vendors, models and programming languages.",
        "Technology, enterprise architecture, software engineering and AI specialists.",
    ),
    "05": (
        "implementation-and-operations",
        "Implementation and operations",
        "Provides a repeatable process to turn a business opportunity into an AI solution in operation.",
        "Product owners, engineering, quality, operations and business process owners.",
    ),
    "06": (
        "people-culture-and-adoption",
        "People, culture and adoption",
        "Turns artificial intelligence into a capability of the organization, not just of technology.",
        "People, change management, internal communications and area leaders.",
    ),
    "07": (
        "measurement-impact-and-value",
        "Measurement, impact and value",
        "Shows with evidence whether the investment in artificial intelligence delivers real results.",
        "Finance, management control, AI leadership and business management.",
    ),
    "08": (
        "audit-and-continuous-improvement",
        "Audit and continuous improvement",
        "Ensures that strategy, policies and systems evolve together with the organization and technology.",
        "Internal audit, quality, AI committee and digital transformation.",
    ),
}

_DOCUMENTOS = {
    "AI-001": (
        "Corporate AI strategy",
        "Vision, mission and purpose; strategic objectives; business alignment; scope; expected benefits; "
        "principles; targets",
    ),
    "AI-002": (
        "Organizational maturity assessment",
        "Current diagnosis; technology capabilities; culture; infrastructure; data quality; human skills; "
        "gaps; organizational readiness",
    ),
    "AI-003": (
        "Corporate AI roadmap",
        "Implementation phases; objectives per period; milestones; dependencies; resources; budget; "
        "progress criteria",
    ),
    "AI-004": (
        "AI operating model and leadership",
        "Executive sponsorship; AI committee; owners; AI Champions; center of excellence; RACI matrix; "
        "decision mechanisms",
    ),
    "AI-005": (
        "Corporate artificial intelligence policy",
        "Permitted, restricted and prohibited uses; scope; obligations; responsibilities; authorizations; "
        "exceptions",
    ),
    "AI-006": (
        "AI governance framework",
        "Governance structure; authorization levels; system classification; oversight; traceability; "
        "escalation; accountability",
    ),
    "AI-007": (
        "Ethics and responsible AI framework",
        "Fairness and bias; transparency; explainability; human rights; non-discrimination; human oversight; "
        "responsibility for decisions",
    ),
    "AI-008": (
        "Risk and compliance management framework",
        "Risk identification, classification and mitigation; impact assessment; regulatory obligations; "
        "intellectual property; legal liability; risk acceptance",
    ),
    "AI-009": (
        "AI security policy",
        "Access control; authentication and authorization; credential management; encryption; prompt "
        "injection; exfiltration; isolation; agent security",
    ),
    "AI-010": (
        "Privacy and data protection policy",
        "Personal data and sensitive information; legal bases for processing; anonymization; retention and "
        "deletion; international transfers; processing by third parties",
    ),
    "AI-011": (
        "Data and knowledge governance framework",
        "Information classification; quality; ownership; permissions; data catalog; traceability; "
        "authorized sources; knowledge bases and RAG access",
    ),
    "AI-012": (
        "AI incident response plan",
        "Detection and reporting; classification; containment; recovery; investigation; communication; "
        "stopping agents; corrective actions",
    ),
    "AI-013": (
        "AI reference architecture",
        "Infrastructure; model integration; APIs; agents; RAG; MCP; multi-agent systems; storage; "
        "interoperability; local or cloud deployment",
    ),
    "AI-014": (
        "Technology evaluation and selection standard",
        "Model and vendor selection; capabilities; costs; performance; licenses; privacy; vendor lock-in; "
        "portability",
    ),
    "AI-015": (
        "AI development and integration standard",
        "Engineering best practices; prompt design; context management; versioning; integration with "
        "existing systems; LLMOps and MLOps; testing; documentation",
    ),
    "AI-016": (
        "Automation and agentic systems standard",
        "Autonomy levels; tool permissions; execution limits; human approval; memory and planning; "
        "traceability; agent coordination; stop mechanisms",
    ),
    "AI-017": (
        "Opportunity identification and prioritization methodology",
        "Problem identification; process analysis; feasibility; impact; effort; risks; costs; "
        "prioritization matrices",
    ),
    "AI-018": (
        "AI solution lifecycle methodology",
        "Discovery; design; experimentation; proof of concept; minimum viable product; pilot; validation; "
        "production; scaling; retirement",
    ),
    "AI-019": (
        "Evaluation and quality assurance framework",
        "Functional evaluations; accuracy; hallucinations; consistency; security; performance; bias; "
        "testing with people; acceptance criteria",
    ),
    "AI-020": (
        "AI operations and monitoring standard",
        "Observability; availability; latency; token consumption; costs; degradation; maintenance and "
        "updates; rollback; business continuity",
    ),
    "AI-021": (
        "Adoption and change management strategy",
        "Cultural barriers; resistance to change; leadership involvement; process transformation; "
        "incentives; feedback; progressive adoption",
    ),
    "AI-022": (
        "Corporate AI training plan",
        "Literacy; role-based skills; learning paths; executive and technical training; assessments; "
        "continuous updating",
    ),
    "AI-023": (
        "Responsible AI use handbook for employees",
        "Good practices; everyday use; verifying answers; permitted information; confidentiality; common "
        "mistakes; reporting problems",
    ),
    "AI-024": (
        "AI communication and community strategy",
        "Internal communication; communities of practice; AI Champions; sharing use cases; shared "
        "resources; support; cross-team collaboration",
    ),
    "AI-025": (
        "AI indicators and metrics framework",
        "KPIs and OKRs; baselines; productivity; quality; adoption; satisfaction; efficiency; security; "
        "measurement frequency",
    ),
    "AI-026": (
        "Financial evaluation and return model",
        "Implementation, operation and maintenance costs; total cost of ownership; return on investment; "
        "tangible and intangible benefits; avoided costs",
    ),
    "AI-027": (
        "Organizational impact assessment framework",
        "Impact on employees, customers and processes; decision quality; innovation; accessibility; "
        "capabilities; sustainability",
    ),
    "AI-028": (
        "AI scaling and portfolio management framework",
        "Criteria to scale, change or stop initiatives; reuse of capabilities; resource allocation; "
        "dependencies; portfolio review",
    ),
    "AI-029": (
        "AI internal audit framework",
        "Technical, operational, ethical and regulatory audits; evidence; compliance; findings; corrective "
        "plans",
    ),
    "AI-030": (
        "AI change management procedure",
        "Updates to models, vendors, prompts, agents, permissions and integrations; change validation; "
        "version control",
    ),
    "AI-031": (
        "Continuous improvement and innovation framework",
        "Lessons learned; controlled experimentation; technology research; policy review; improvement cycles",
    ),
    "AI-032": (
        "Document management and traceability standard",
        "Naming; versioning; owners; approvals; evidence; decision history; review frequency; retention",
    ),
}

_PLANTILLAS = {
    "TPL-001": ("AI use case canvas", "Identify AI opportunities."),
    "TPL-002": ("AI business case", "Justify an investment."),
    "TPL-003": ("AI strategy executive summary", "Present a proposal to management."),
    "TPL-004": ("AI risk assessment", "Assess risks."),
    "TPL-005": ("AI impact assessment", "Assess human and organizational impacts."),
    "TPL-006": ("AI privacy assessment", "Assess the processing of personal data."),
    "TPL-007": ("AI vendor assessment", "Assess vendors."),
    "TPL-008": ("AI model evaluation", "Evaluate and compare models."),
    "TPL-009": ("AI project charter", "Formalize an initiative."),
    "TPL-010": ("AI pilot plan", "Plan a pilot."),
    "TPL-011": ("AI evaluation plan", "Define evaluations and metrics."),
    "TPL-012": ("Human oversight plan", "Establish human oversight."),
    "TPL-013": ("Deployment checklist", "Validate the move to production."),
    "TPL-014": ("AI incident report", "Document incidents."),
    "TPL-015": ("AI adoption plan", "Plan adoption."),
    "TPL-016": ("AI return report", "Assess the return on investment."),
    "TPL-017": ("AI audit checklist", "Carry out audits."),
    "TPL-018": ("AI lessons learned", "Document lessons learned."),
    "TPL-019": ("AI decision record", "Record decisions and their rationale."),
    "TPL-020": ("AI retirement plan", "Plan the retirement of systems."),
}

_REGISTROS = {
    "REG-001": "Artificial intelligence systems inventory",
    "REG-002": "Approved models catalog",
    "REG-003": "Approved tools catalog",
    "REG-004": "AI vendor register",
    "REG-005": "Corporate risk register",
    "REG-006": "Incident register",
    "REG-007": "AI initiatives portfolio",
    "REG-008": "Agents and automations register",
    "REG-009": "Decisions and approvals register",
    "REG-010": "Training and skills register",
    "REG-011": "Indicators and impact register",
    "REG-012": "Audits and corrective actions register",
    "REG-013": "Policy exceptions register",
    "REG-014": "Versions and changes register",
    "REG-015": "Regulatory obligations register",
}


def _doc(doc: Documento) -> Documento:
    titulo, temas = _DOCUMENTOS[doc.codigo]
    return replace(doc, titulo=titulo, temas=tuple(t.strip() for t in temas.split(";")), original=doc.titulo)


def _pilar(pilar: Pilar) -> Pilar:
    slug, titulo, proposito, responsables = _PILARES[pilar.numero]
    return replace(
        pilar,
        slug=slug,
        titulo=titulo,
        proposito=proposito,
        responsables=responsables,
        documentos=tuple(_doc(d) for d in pilar.documentos),
        prefijo=RUTA + "pillars/",
    )


PILARES: tuple[Pilar, ...] = tuple(_pilar(p) for p in es.PILARES)
DOCUMENTOS: tuple[Documento, ...] = tuple(d for p in PILARES for d in p.documentos)
PLANTILLAS: tuple[Plantilla, ...] = tuple(
    replace(t, titulo=_PLANTILLAS[t.codigo][0], finalidad=_PLANTILLAS[t.codigo][1], original=t.titulo)
    for t in es.PLANTILLAS
)
REGISTROS: tuple[Registro, ...] = tuple(
    replace(r, titulo=_REGISTROS[r.codigo], original=r.titulo) for r in es.REGISTROS
)

GUIA = Plantilla(
    "BEAIF-000",
    "Framework guide",
    "Overview of pillars, cycle, document structure and references.",
    0,
)

INDEPENDENCIA: tuple[str, ...] = (
    "The organization and its industry",
    "The size and structure of the company",
    "Artificial intelligence vendors",
    "The models and technologies used",
    "Business areas",
    "Specific use cases",
    "Local or cloud infrastructure",
    "Generative, predictive and agentic AI",
)

PRINCIPIOS_OPENAI: tuple[Principio, ...] = (
    Principio("Align", "Align", "Connect AI with strategy, objectives and leadership.", "Pillars 01 and 07"),
    Principio("Activate", "Activate", "Enable people through training, culture and adoption.", "Pillar 06"),
    Principio(
        "Amplify", "Amplify", "Share results and scale capabilities across teams.", "Pillars 06, 07 and 08"
    ),
    Principio(
        "Accelerate",
        "Accelerate",
        "Ease implementation and shorten decision times.",
        "Pillars 04 and 05",
    ),
    Principio(
        "Govern", "Govern", "Manage risks and responsibilities with clear rules.", "Pillars 02, 03 and 08"
    ),
)

PASOS: tuple[Paso, ...] = (
    Paso("01", "Diagnose", "Understand the organization's maturity and readiness."),
    Paso("02", "Align", "Define strategy, objectives and leadership."),
    Paso("03", "Govern", "Set policies, risks and responsibilities."),
    Paso("04", "Identify", "Discover and prioritize opportunities."),
    Paso("05", "Experiment", "Run proofs of concept and pilots."),
    Paso("06", "Evaluate", "Validate quality, security and impact."),
    Paso("07", "Implement", "Deploy the approved solutions."),
    Paso("08", "Adopt", "Train people and transform processes."),
    Paso("09", "Measure", "Demonstrate results and value created."),
    Paso("10", "Scale and improve", "Expand, change or retire solutions."),
)

ETAPAS: tuple[Etapa, ...] = (
    Etapa(
        1,
        "Organizational foundations",
        "Strategy, maturity, leadership, governance, policies, ethics, risks and roadmap.",
    ),
    Etapa(
        2,
        "Technology foundations",
        "Security, privacy, data, architecture, development, vendors, agents and incidents.",
    ),
    Etapa(
        3,
        "Implementation and adoption",
        "Prioritization, lifecycle, quality, operations, training, culture and communication.",
    ),
    Etapa(
        4,
        "Consolidation and scaling",
        "Indicators, return, impact, scaling, audit and continuous improvement.",
    ),
)

ESTRUCTURA: tuple[str, ...] = (
    "Cover and document identification",
    "Version control",
    "Executive summary",
    "Purpose",
    "General and specific objectives",
    "Scope and applicability",
    "Definitions and terminology",
    "Core principles",
    "Roles and responsibilities",
    "Content development",
    "Applicable policies, standards or procedures",
    "Controls and validation mechanisms",
    "Compliance indicators",
    "Risks and considerations",
    "Exception management",
    "Related documents",
    "Regulatory and bibliographic references",
    "Review frequency",
    "Approvals",
    "Appendices",
)

PRINCIPIOS_BEAIF: tuple[str, ...] = (
    "Agnostic of technologies and vendors.",
    "Independent of the organization's size and sector.",
    "Modular and adaptable to the maturity level.",
    "People-centered.",
    "Focused on measurable results.",
    "Secure and responsible by design.",
    "Compatible with international standards.",
    "Applicable to private companies and public institutions.",
    "Ready for autonomous and agentic systems.",
    "Open to community contributions.",
)

_APLICACIONES = {
    "OpenAI Academy · AI Leadership": "Strategy, leadership and adoption.",
    "OpenAI · Staying ahead in the age of AI": "Leadership principles Align, Activate, Amplify, Accelerate "
    "and Govern.",
    "OpenAI · AI Champion Programs": "Leadership and communities of practice.",
    "ISO/IEC 42001": "Artificial intelligence management system.",
    "ISO/IEC 23894": "AI risk management.",
    "ISO/IEC 27001": "Information security.",
    "ISO/IEC 27701": "Privacy management.",
    "NIST AI RMF": "AI risk and trust management through Govern, Map, Measure and Manage.",
    "NIST Cybersecurity Framework": "Cybersecurity management.",
    "OWASP GenAI Security Project": "Security of generative and agentic applications.",
    "COBIT": "Technology governance.",
    "ITIL": "Technology service management.",
    "RGPD · Reglamento (UE) 2016/679": "Personal data protection where applicable.",
    "Reglamento de IA de la UE · Reglamento (UE) 2024/1689": "AI regulation where applicable.",
    "Chile · Ley 21.719": "Personal data protection. Check the official text for its effective date.",
}

_NOMBRES = {
    "RGPD · Reglamento (UE) 2016/679": "GDPR · Regulation (EU) 2016/679",
    "Reglamento de IA de la UE · Reglamento (UE) 2024/1689": "EU AI Act · Regulation (EU) 2024/1689",
    "Chile · Ley 21.719": "Chile · Law 21.719",
}

REFERENCIAS: tuple[Referencia, ...] = tuple(
    Referencia(_NOMBRES.get(r.nombre, r.nombre), _APLICACIONES[r.nombre], r.url) for r in es.REFERENCIAS
)

TOTALES = es.TOTALES

TEXTOS: dict[str, str] = {
    "lang": "en",
    "inicio": "Home",
    "volver": "← BEAIF",
    "pilar": "Pillar",
    "etapa": "Stage",
    "aviso_aria": "Independence notice",
    "licencia_antes": "Documents licensed under",
    "licencia_despues": ". You may adapt and share them with attribution to BLANDSKRON SpA.",
    "nota_idioma": (
        "Documents, templates and registers are downloaded in Spanish. The framework guide is also "
        "available in English."
    ),
    # Home
    "eyebrow": "AI leadership · BEAIF",
    "descargar_guia": "Download the framework guide",
    "ver_pilares": "See the pillars",
    "agnostico_eyebrow": "An agnostic framework",
    "agnostico_h2": "Adopting AI is an organizational decision, not just a technology one.",
    "agnostico_p1": (
        "Adding tools, building agents or automating processes is not enough. An AI strategy identifies "
        "opportunities, manages risks, assigns responsibilities, builds people's skills and measures the "
        "value it creates."
    ),
    "agnostico_p2": (
        "BEAIF brings those decisions together in cross-cutting documents you can reuse in every initiative, "
        "without starting from scratch. It is independent of:"
    ),
    "pilares_eyebrow": "Eight pillars",
    "pilares_h2": f"{TOTALES['documentos']} corporate documents in {TOTALES['pilares']} pillars.",
    "documentos_n": "documents",
    "cifras_aria": "The framework in numbers",
    "cifra_pilares": "Pillars",
    "cifra_documentos": "Documents",
    "cifra_plantillas": "Templates",
    "cifra_registros": "Registers",
    "cifra_instrumentos": "Instruments",
    "openai_eyebrow": "Five leadership principles",
    "openai_h2": "It covers the principles of OpenAI's leadership guide.",
    "openai_antes": "The guide",
    "openai_despues": "proposes five principles to lead AI adoption. This is how BEAIF addresses them:",
    "ciclo_eyebrow": "Implementation cycle",
    "ciclo_h2": "Ten steps that repeat for as long as the organization uses AI.",
    "ciclo_enlace": "See the cycle and the build order",
    "principios_eyebrow": "BEAIF principles",
    "principios_h2": "Designed to serve any organization.",
    "principios_nota": (
        f"The {TOTALES['instrumentos']} instruments are a catalog, not an obligation. A small company can "
        "combine several into a single document; a large organization may need them separately."
    ),
    "contacto_h2": "We help you adapt BEAIF to your organization.",
    "contacto_p": (
        "The first meeting takes 30 minutes. We review your starting point and suggest where to begin."
    ),
    "contacto_boton": "Book a meeting",
    # Pillar
    "responsables": "Owners:",
    "documentos_h2": "Corporate documents",
    "aborda": "What it covers",
    "relacionados_h2": "Templates and registers from the same stage",
    "paginacion_aria": "Pillars",
    # Cycle
    "pasos_h2": "Ten permanent steps",
    "pasos_p": (
        "All documents support the same cycle. After step 10, the organization diagnoses again with what "
        "it has learned."
    ),
    "etapas_h2": "Four stages to build the documentation",
    "etapas_p": (
        f"We do not recommend writing all {TOTALES['pilares']} pillars at once. Each stage adds eight "
        "documents and leaves the organization at a stable point."
    ),
    "acumulados": f"of {TOTALES['documentos']} documents in total",
    # Structure
    "estructura_p": (
        "All documents share this base so they are read and maintained the same way. Each one adapts it to "
        "its nature: a policy, a methodology and a technical standard serve different purposes and do not "
        "need the same depth in every section."
    ),
    "estructura_nota": (
        "The fields your organization must complete (name, owners, dates and approvals) appear as blank "
        "lines to fill in, never as text in brackets."
    ),
    # References
    "referencias_p": (
        "BEAIF does not depend on a single vendor. We use these references to check each document. We "
        "consulted the sources in December 2026; always review the current version before applying them."
    ),
    "referencias_h2": "About the use of these references",
    "referencias_p2": (
        "Following a standard as a reference is not the same as being certified. ISO does not certify "
        "organizations: accredited independent bodies do. OpenAI's principles are cited by name; the "
        "descriptions on this page are our own."
    ),
}

PAGINAS: dict[str, tuple[str, str]] = {
    "plantillas": (
        "Templates",
        "Twenty templates to apply the framework consistently in every AI initiative.",
    ),
    "registros": (
        "Registers",
        "Fifteen permanent registers to keep visibility over AI in your organization.",
    ),
    "ciclo": (
        "Implementation cycle",
        "Ten permanent steps to implement AI and four stages to build the documentation.",
    ),
    "estructura": ("Structure of each document", "The twenty sections shared by the framework's documents."),
    "referencias": ("References", "International standards and frameworks that complement BEAIF."),
}

ENTRADAS: dict[str, str] = {
    "plantillas": (
        "Corporate documents define how the organization acts. Templates apply those definitions to each "
        "initiative, always with the same structure."
    ),
    "registros": (
        "Registers stay alive for as long as the organization uses AI. You can keep them in a spreadsheet, "
        "a governance platform, a database or an internal application."
    ),
}

DESCRIPCION = (
    "Open framework by BLANDSKRON SpA for the strategy, governance, implementation, adoption and "
    "continuous improvement of artificial intelligence in organizations."
)

ESPECIAL: dict = {
    "nav": ("Templates", "Registers", "Cycle", "References"),
    "cta": "Let's talk",
    "columnas": ("Framework", "Resources", "Legal"),
    "enlaces": {
        "pilares": "Pillars",
        "ciclo": "Cycle",
        "estructura": "Structure",
        "plantillas": "Templates",
        "registros": "Registers",
        "referencias": "References",
        "licencia": "License",
        "privacidad": "Privacy (Spanish)",
        "terminos": "Terms (Spanish)",
    },
    "pie": "{nombre} is an open framework by BLANDSKRON SpA under the {licencia} license.",
    "idioma": ("es", "Español"),
}

SECCIONES = {
    "plantillas": "templates/",
    "registros": "registers/",
    "ciclo": "cycle/",
    "estructura": "structure/",
    "referencias": "references/",
}


def pilar_por_slug(slug: str) -> Pilar | None:
    return next((p for p in PILARES if p.slug == slug), None)


def relacionados(pilar: Pilar) -> tuple[tuple[Plantilla, ...], tuple[Registro, ...]]:
    etapas = {d.etapa for d in pilar.documentos}
    return (
        tuple(t for t in PLANTILLAS if t.etapa in etapas),
        tuple(r for r in REGISTROS if r.etapa in etapas),
    )


def rutas_idioma() -> tuple[str, ...]:
    return (RUTA, *(p.url for p in PILARES), *(RUTA + s for s in SECCIONES.values()))


def todos_los_descargables():
    return (GUIA, *DOCUMENTOS, *PLANTILLAS, *REGISTROS)
