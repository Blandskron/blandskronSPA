"""Contenido contrastado con Blandskron/KronFlow v2.0.0 (11-12-2026): README, CHANGELOG, SECURITY,
RELEASE_READINESS, THIRD_PARTY y backend/baileys/README. Licencia Apache-2.0 verificada por la API."""

from config.context_processors import COMUNA, DIRECCION

DOMICILIO = f"{DIRECCION}, {COMUNA}, Chile"


def content(lang):
    def t(es, en):
        return en if lang == "en" else es

    repo = "https://github.com/Blandskron/KronFlow"
    src = repo + "/blob/main/"
    pages = "https://blandskron.github.io/KronFlow/"
    contact = ("contacto@blandskron.com", "mailto:contacto@blandskron.com")
    issues = ("GitHub Issues", repo + "/issues")
    advisory = (t("Reporte privado en GitHub", "Private report on GitHub"), repo + "/security/advisories/new")
    releases = ("GitHub Releases", repo + "/releases")
    deploy = (t("Guía de despliegue", "Deployment guide"), src + "deploy/README.md")
    return {
        "": (
            "Smart conversations. Seamless automation.",
            t(
                "CRM open source para WhatsApp. Reúne conversaciones, contactos y oportunidades, y deja "
                "que un agente de IA proponga respuestas que tu equipo revisa antes de actuar.",
                "Open-source CRM for WhatsApp. Bring conversations, contacts and deals together, and let "
                "an AI agent propose replies that your team reviews before acting.",
            ),
            [
                (
                    t("Una bandeja compartida", "One shared inbox"),
                    t(
                        "Atiende WhatsApp con todo el equipo. Cada conversación puede pasar del agente "
                        "de IA a una persona y volver, con filtros por estado y prioridad.",
                        "Handle WhatsApp as a team. Each conversation can move from the AI agent to a "
                        "person and back, with filters by status and priority.",
                    ),
                ),
                (
                    t("IA con contexto y control humano", "AI with context and human control"),
                    t(
                        "El agente responde con el contexto que cargas, como catálogo, políticas o "
                        "preguntas frecuentes, y muestra las fuentes. Las acciones sensibles quedan como "
                        "propuestas para revisión humana.",
                        "The agent answers from the context you load, such as catalogues, policies or "
                        "FAQs, and shows its sources. Sensitive actions stay as proposals for human "
                        "review.",
                    ),
                ),
                (
                    t("Contactos, pipeline y métricas", "Contacts, pipeline and metrics"),
                    t(
                        "Registra consentimientos, sigue oportunidades por etapa, organiza campañas y "
                        "revisa los indicadores comerciales de cada empresa.",
                        "Record consent, track deals by stage, organise campaigns and review each "
                        "company's sales metrics.",
                    ),
                ),
                (
                    t("Tu infraestructura, tus datos", "Your infrastructure, your data"),
                    t(
                        "Se instala con Docker Compose. Cada empresa opera en su propio esquema de "
                        "PostgreSQL, con auditoría encadenada y flujos de exportación, rectificación y "
                        "borrado de datos.",
                        "Runs with Docker Compose. Each company works in its own PostgreSQL schema, with a "
                        "chained audit log and data export, correction and erasure flows.",
                    ),
                ),
            ],
            [
                (t("Código en GitHub", "Source on GitHub"), repo),
                (t("Página del proyecto", "Project page"), pages),
            ],
        ),
        "download": (
            t("Instalación", "Install"),
            t(
                "Versiones estables de KronFlow Community. Se distribuyen como código fuente para "
                "desplegar con Docker Compose.",
                "Stable KronFlow Community releases. They ship as source code to deploy with Docker Compose.",
            ),
            [
                (
                    t("Inicio rápido", "Quick start"),
                    t(
                        "Con Docker Desktop o Docker Engine y el plugin Compose, ejecuta «docker compose "
                        "up --build --wait» desde la raíz del repositorio. El primer arranque genera "
                        "credenciales privadas y no necesita un archivo .env.",
                        "With Docker Desktop or Docker Engine and the Compose plugin, run “docker compose "
                        "up --build --wait” from the repository root. The first start generates private "
                        "credentials and needs no .env file.",
                    ),
                ),
                (
                    t("Prueba con datos de ejemplo", "Try it with sample data"),
                    t(
                        "El modo demo («compose.demo.yaml») crea un administrador y un contexto "
                        "empresarial genérico. Úsalo por separado del despliegue estándar.",
                        "Demo mode (“compose.demo.yaml”) creates an administrator and a generic business "
                        "context. Run it separately from the standard deployment.",
                    ),
                ),
                (
                    t("Actualizar desde v1.0.0", "Upgrading from v1.0.0"),
                    t(
                        "Sigue las acciones del operador del CHANGELOG: renombrar variables, mover "
                        "adjuntos y recrear los servicios con «--remove-orphans».",
                        "Follow the operator actions in the CHANGELOG: rename variables, move attachments "
                        "and recreate services with “--remove-orphans”.",
                    ),
                ),
            ],
            [
                (t("Guía de inicio", "Getting started"), repo + "#inicio-rápido-local"),
                deploy,
                releases,
            ],
        ),
        "docs": (
            t("Documentación", "Documentation"),
            t(
                "Arquitectura, despliegue, servicios y sistema de diseño de KronFlow.",
                "KronFlow architecture, deployment, services and design system.",
            ),
            [
                (
                    t("Arquitectura", "Architecture"),
                    t(
                        "Cinco servicios: identidad y permisos (Django), operación del CRM, agente "
                        "conversacional con RAG y correo (FastAPI), y conector de WhatsApp (Node). Dos "
                        "aplicaciones Angular: el CRM y la página pública.",
                        "Five services: identity and permissions (Django), CRM operations, a "
                        "conversational agent with RAG and email (FastAPI), and a WhatsApp connector "
                        "(Node). Two Angular apps: the CRM and the public site.",
                    ),
                ),
                (
                    t("Canales y proveedor de IA", "Channels and AI provider"),
                    t(
                        "Vincula WhatsApp con un código QR por empresa. El agente usa Groq si configuras "
                        "su clave, o un modo local para pruebas.",
                        "Link WhatsApp with a QR code per company. The agent uses Groq when you configure "
                        "its key, or a local mode for testing.",
                    ),
                ),
                (
                    t("Calidad verificable", "Verifiable quality"),
                    t(
                        "Los informes del repositorio documentan las auditorías por servicio, la "
                        "accesibilidad WCAG 2.2 AA del CRM y las pruebas de CI.",
                        "Repository reports document per-service audits, CRM WCAG 2.2 AA accessibility "
                        "and CI tests.",
                    ),
                ),
            ],
            [
                ("README", repo + "#readme"),
                (t("Arquitectura", "Architecture"), src + "ARCHITECTURE.md"),
                deploy,
                ("Design System", src + "frontend/design-system/DESIGN_SYSTEM.md"),
                (t("Auditoría frontend", "Frontend audit"), src + "frontend/audit/FINAL_REPORT.md"),
                (t("Contribuir", "Contributing"), src + "CONTRIBUTING.md"),
            ],
        ),
        "support": (
            t("Soporte", "Support"),
            t(
                "Usa GitHub Issues para errores y propuestas públicas. Para implementar KronFlow en tu "
                "empresa, escríbenos.",
                "Use GitHub Issues for public bugs and proposals. To roll out KronFlow in your company, "
                "email us.",
            ),
            [
                (
                    t("¿Cómo reporto un error?", "How do I report a bug?"),
                    t(
                        "Abre un issue con la versión, el servicio afectado y los pasos para reproducirlo "
                        "con datos sintéticos. No incluyas credenciales ni datos de clientes.",
                        "Open an issue with the version, affected service and steps to reproduce it with "
                        "synthetic data. Leave out credentials and customer data.",
                    ),
                ),
                (
                    t("¿Puedo usarlo en producción?", "Can I use it in production?"),
                    t(
                        "Revisa antes la guía de despliegue y los controles externos de la revisión de "
                        "release: respaldo cifrado, revisión legal y pruebas en tu entorno.",
                        "First review the deployment guide and the external gates in the release review: "
                        "encrypted backups, legal review and tests in your environment.",
                    ),
                ),
                (
                    t("¿Ayudan a implementarlo?", "Can you help us implement it?"),
                    t(
                        "Sí. Acompañamos la instalación, la carga del contexto del agente y la "
                        "integración con tus sistemas como parte de nuestros servicios.",
                        "Yes. We support installation, loading the agent's context and integration with "
                        "your systems as part of our services.",
                    ),
                ),
            ],
            [issues, contact, (t("Agenda una reunión", "Book a meeting"), "/contacto/")],
        ),
        "security": (
            t("Seguridad", "Security"),
            t(
                "Reporta vulnerabilidades de KronFlow de forma privada mediante GitHub.",
                "Report KronFlow vulnerabilities privately through GitHub.",
            ),
            [
                (
                    t("Reporte responsable", "Responsible disclosure"),
                    t(
                        "Usa el formulario privado de GitHub con la versión o commit, el componente, el "
                        "impacto y los pasos con datos sintéticos. No abras un issue público.",
                        "Use GitHub's private form with the version or commit, component, impact and "
                        "steps using synthetic data. Do not open a public issue.",
                    ),
                ),
                (
                    t("Antes de exponer una instancia", "Before exposing an instance"),
                    t(
                        "Revisa el aislamiento por empresa, las claves de firma, las credenciales internas "
                        "y el tráfico hacia proveedores. Nunca publiques el .env, claves, sesiones de "
                        "WhatsApp, registros ni respaldos.",
                        "Review tenant isolation, signing keys, internal credentials and provider "
                        "traffic. Never publish the .env, keys, WhatsApp sessions, logs or backups.",
                    ),
                ),
            ],
            [advisory, ("SECURITY.md", src + "SECURITY.md"), deploy],
        ),
        "changelog": (
            t("Historial de versiones", "Release history"),
            t(
                "Versiones estables publicadas y cambios registrados en CHANGELOG.md.",
                "Published stable releases and changes recorded in CHANGELOG.md.",
            ),
            [],
            [("CHANGELOG.md", src + "CHANGELOG.md"), releases],
        ),
        "terms": (
            t("Términos de uso", "Terms of use"),
            t(
                "Condiciones de BLANDSKRON SpA para KronFlow Community · 14 de diciembre de 2026.",
                "BLANDSKRON SpA terms for KronFlow Community · 14 December 2026.",
            ),
            [
                (
                    t("Licencia", "Licence"),
                    t(
                        "KronFlow se distribuye bajo la Apache License 2.0. Revisa también las licencias "
                        "de terceros del repositorio antes de redistribuir imágenes o paquetes.",
                        "KronFlow is distributed under the Apache License 2.0. Also review the "
                        "repository's third-party licences before redistributing images or packages.",
                    ),
                ),
                (
                    t("WhatsApp", "WhatsApp"),
                    t(
                        "KronFlow es independiente y no tiene afiliación ni respaldo de Meta o WhatsApp. "
                        "El conector usa WhatsApp Web mediante la biblioteca Baileys, que no es una API "
                        "oficial. Revisa los términos de WhatsApp y el riesgo para tu cuenta antes de "
                        "usarlo.",
                        "KronFlow is independent and not affiliated with or endorsed by Meta or WhatsApp. "
                        "The connector uses WhatsApp Web through the Baileys library, which is not an "
                        "official API. Review WhatsApp's terms and the risk to your account before use.",
                    ),
                ),
                (
                    t("Uso responsable", "Responsible use"),
                    t(
                        "Escribe solo a contactos que hayan dado su consentimiento y respeta las bajas. "
                        "La IA puede equivocarse: revisa las propuestas antes de aprobarlas.",
                        "Message only contacts who have given consent and honour opt-outs. AI can make "
                        "mistakes: review proposals before approving them.",
                    ),
                ),
                (
                    t("Derechos", "Rights"),
                    t(
                        f"BLANDSKRON SpA tiene domicilio en {DOMICILIO}. Rige la legislación chilena sin "
                        "perjuicio de las normas imperativas aplicables en tu jurisdicción. El software se "
                        "entrega «tal cual», según la licencia.",
                        f"BLANDSKRON SpA is domiciled at {DOMICILIO}. Chilean law applies subject to "
                        "mandatory rules in your jurisdiction. The software is provided “as is” under "
                        "the licence.",
                    ),
                ),
            ],
            [("LICENSE", src + "LICENSE"), (t("Terceros", "Third parties"), src + "THIRD_PARTY.md"), contact],
        ),
        "privacy": (
            t("Privacidad", "Privacy"),
            t(
                "KronFlow Community · BLANDSKRON SpA, Chile · 14 de diciembre de 2026. Según la "
                "documentación de la versión v2.0.0.",
                "KronFlow Community · BLANDSKRON SpA, Chile · 14 December 2026. Based on the v2.0.0 "
                "documentation.",
            ),
            [
                (
                    t("Quién responde por los datos", "Who is responsible for the data"),
                    t(
                        "KronFlow Community se instala en tu infraestructura. Quien opera la instancia "
                        "decide qué datos trata y responde por ellos ante sus contactos. BLANDSKRON SpA no "
                        "opera tu instancia.",
                        "KronFlow Community runs on your infrastructure. Whoever operates the instance "
                        "decides which data it processes and is accountable to its contacts. BLANDSKRON "
                        "SpA does not operate your instance.",
                    ),
                ),
                (
                    t("Qué datos trata", "What data it processes"),
                    t(
                        "Cuentas de usuario, contactos, consentimientos, conversaciones, adjuntos, "
                        "oportunidades y el contexto que cargas para el agente. El repositorio incluye un "
                        "inventario de datos personales y una plantilla de evaluación de impacto.",
                        "User accounts, contacts, consent records, conversations, attachments, deals and "
                        "the context you load for the agent. The repository includes a personal data "
                        "inventory and an impact assessment template.",
                    ),
                ),
                (
                    t("Proveedores que configuras", "Providers you configure"),
                    t(
                        "Según tu configuración, pueden recibir datos WhatsApp, Groq para la IA, Resend "
                        "para el correo y Google para el inicio de sesión. Revisa sus políticas y "
                        "transferencias internacionales antes de activarlos.",
                        "Depending on your setup, WhatsApp, Groq for AI, Resend for email and Google for "
                        "sign-in may receive data. Review their policies and international transfers "
                        "before enabling them.",
                    ),
                ),
                (
                    t("Derechos de las personas", "Data subject rights"),
                    t(
                        "KronFlow incluye flujos para exportar, rectificar, restringir y borrar datos de "
                        "un contacto. Atiende esas solicitudes conforme a la Ley 19.628 modificada por la "
                        "Ley 21.719 y al RGPD cuando aplique.",
                        "KronFlow includes flows to export, correct, restrict and erase a contact's data. "
                        "Handle those requests under Chilean Law 19,628 as amended by Law 21,719 and the "
                        "GDPR where applicable.",
                    ),
                ),
                (
                    t("Cuando nos escribes", "When you contact us"),
                    t(
                        f"BLANDSKRON SpA, con domicilio en {DOMICILIO}, trata el correo que nos envías "
                        "solo para responderte. Puedes pedir acceso o eliminación escribiéndonos.",
                        f"BLANDSKRON SpA, {DOMICILIO}, uses the email you send us only to reply. You can "
                        "request access or deletion by writing to us.",
                    ),
                ),
            ],
            [
                (t("Inventario de datos", "Data inventory"), src + "compliance/data_inventory.yaml"),
                ("DPIA", src + "compliance/DPIA_TEMPLATE_ISO29134.md"),
                contact,
                (t("Privacidad del sitio", "Website privacy (Spanish)"), "/privacidad/"),
            ],
        ),
    }
