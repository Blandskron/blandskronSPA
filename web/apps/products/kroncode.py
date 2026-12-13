"""Contenido contrastado con Blandskron/KronCode dc23348."""

from config.context_processors import COMUNA, DIRECCION

DOMICILIO = f"{DIRECCION}, {COMUNA}, Chile"


def content(lang):
    def t(es, en):
        return en if lang == "en" else es

    repo = "https://github.com/Blandskron/KronCode"
    src = repo + "/blob/main/"
    contact = ("contacto@blandskron.com", "mailto:contacto@blandskron.com")
    issues = ("GitHub Issues", repo + "/issues")
    setup = (t("Guía de instalación", "Setup guide"), src + "DEVELOPMENT.md")
    releases = ("GitHub Releases", repo + "/releases")
    security = ("SECURITY.md", src + "SECURITY.md")
    return {
        "": (
            "Your Code. Your Models. Your Agents.",
            t(
                "Un entorno de desarrollo con IA en tu equipo. Edita código, elige el modelo y revisa "
                "cada cambio que propone el agente.",
                "An AI development environment on your machine. Edit code, choose your model and review "
                "each change the agent proposes.",
            ),
            [
                (
                    t("Explora tu proyecto", "Explore your project"),
                    t(
                        "Abre archivos con Ctrl+P, busca texto en el proyecto y compara versiones en el "
                        "editor Monaco.",
                        "Open files with Ctrl+P, search your project and compare versions in the Monaco "
                        "editor.",
                    ),
                ),
                (
                    t("Elige dónde ejecutar la IA", "Choose where AI runs"),
                    t(
                        "Usa modelos GGUF con llama.cpp o configura un proveedor. Los proyectos nuevos "
                        "restringen la inferencia a modelos locales por defecto.",
                        "Use GGUF models with llama.cpp or configure a provider. New projects default to "
                        "local inference only.",
                    ),
                ),
                (
                    t("Revisa antes de ejecutar", "Review before running"),
                    t(
                        "En modo asistido, inspecciona las ediciones y aprueba por paso las acciones que "
                        "modifican archivos o ejecutan procesos.",
                        "In assisted mode, inspect edits and approve steps that modify files or run "
                        "processes.",
                    ),
                ),
            ],
            [(t("Código en GitHub", "Source on GitHub"), repo)],
        ),
        "download": (
            t("Descargas", "Downloads"),
            t(
                "Consulta los archivos publicados para Windows, macOS y Linux. La disponibilidad depende "
                "de cada versión.",
                "Check published files for Windows, macOS and Linux. Availability varies by release.",
            ),
            [
                (
                    t("Desde el repositorio", "From the repository"),
                    t(
                        "Para probar la versión en desarrollo, sigue la guía de instalación. Comprueba "
                        "los requisitos de Python y los de tu modelo antes de empezar.",
                        "To try the development build, follow the setup guide. Check Python and model "
                        "requirements before you start.",
                    ),
                )
            ],
            [setup, releases],
        ),
        "docs": (
            t("Documentación", "Documentation"),
            t(
                "De la instalación a tu primera revisión de código con KronCode.",
                "From setup to your first code review with KronCode.",
            ),
            [
                (
                    t("Configura el entorno", "Set up your environment"),
                    t(
                        "Sigue la guía de instalación, inicia el servicio local y abre una carpeta de "
                        "prueba como proyecto.",
                        "Follow the setup guide, start the local service and open a sample folder as a "
                        "project.",
                    ),
                ),
                (
                    t("Prepara el modelo", "Prepare your model"),
                    t(
                        "Comprueba los recursos de tu equipo en el gestor de modelos. Selecciona un "
                        "modelo local compatible para el chat.",
                        "Check your hardware in the model manager. Choose a compatible local model for chat.",
                    ),
                ),
                (
                    t("Compara cambios", "Compare changes"),
                    t(
                        "Abre un archivo con Ctrl+P. Revisa las diferencias antes de guardar y conserva "
                        "una copia del original en Git.",
                        "Open a file with Ctrl+P. Review differences before saving and keep the original "
                        "in Git.",
                    ),
                ),
            ],
            [
                setup,
                (t("Índice", "Index"), src + "docs/index.md"),
                (
                    t("Arquitectura actual", "Current architecture"),
                    src + "docs/architecture/current_architecture.md",
                ),
                ("Roadmap", src + "docs/roadmap/ROADMAP.md"),
            ],
        ),
        "support": (
            t("Soporte técnico", "Technical support"),
            t(
                "Escríbenos con tu sistema operativo, versión, pasos y error sin datos personales. Usa "
                "GitHub Issues para problemas públicos.",
                "Email us your OS, version, steps and error without personal data. Use GitHub Issues for "
                "public problems.",
            ),
            [
                (
                    t(
                        "¿Por qué no puedo usar un proveedor remoto?",
                        "Why is my remote provider unavailable?",
                    ),
                    t(
                        "Comprueba la restricción de modelos locales del proyecto. Antes de cambiarla, "
                        "revisa qué contexto puedes compartir.",
                        "Check the project's local-only setting. Before changing it, review what context "
                        "you can share.",
                    ),
                ),
                (
                    t("¿Qué hago si no carga el modelo?", "What if the model fails to load?"),
                    t(
                        "Verifica que el archivo GGUF esté completo y que dispongas de suficiente "
                        "memoria. Prueba con un modelo más pequeño.",
                        "Verify that the GGUF file is complete and enough memory is available. Try a "
                        "smaller model.",
                    ),
                ),
                (
                    t("¿Encontraste una vulnerabilidad?", "Found a vulnerability?"),
                    t(
                        "Usa el canal privado indicado en Seguridad. Evita publicar detalles en Issues.",
                        "Use the private channel under Security. Keep details out of public issues.",
                    ),
                ),
            ],
            [contact, issues, setup],
        ),
        "security": (
            t("Seguridad", "Security"),
            t(
                "Reporta vulnerabilidades de KronCode de forma privada a BLANDSKRON SpA.",
                "Report KronCode vulnerabilities privately to BLANDSKRON SpA.",
            ),
            [
                (
                    t("Reporte responsable", "Responsible disclosure"),
                    t(
                        "Escríbenos con el asunto «KronCode Security», versión afectada, impacto y pasos "
                        "mínimos. Omite claves, datos personales y código confidencial. Evita abrir un "
                        "issue público.",
                        "Email us with the subject “KronCode Security”, affected version, impact and "
                        "minimal steps. Omit keys, personal data and confidential code. Avoid public "
                        "issues.",
                    ),
                ),
                (
                    t("Protege tu proyecto", "Protect your project"),
                    t(
                        "El servicio de escritorio escucha en 127.0.0.1. Revisa las aprobaciones del "
                        "agente. Incluso una prueba puede ejecutar código del proyecto.",
                        "The desktop service listens on 127.0.0.1. Review agent approvals. Even a test "
                        "can run project code.",
                    ),
                ),
            ],
            [contact, security],
        ),
        "changelog": (
            t("Historial de versiones", "Release history"),
            t(
                "Distingue las versiones publicadas de los cambios en desarrollo registrados en "
                "CHANGELOG.md.",
                "Compare published releases with work in progress recorded in CHANGELOG.md.",
            ),
            [],
            [("CHANGELOG.md", src + "CHANGELOG.md"), releases],
        ),
        "terms": (
            t("Términos de uso", "Terms of use"),
            t(
                "Condiciones de BLANDSKRON SpA para KronCode · 13 de diciembre de 2026.",
                "BLANDSKRON SpA terms for KronCode · 13 December 2026.",
            ),
            [
                (
                    t("Código y licencias", "Code and licensing"),
                    t(
                        "El repositorio es público. Esta página no otorga una licencia de copia, "
                        "modificación o distribución. Verifica los permisos de cada versión, dependencia "
                        "y modelo antes de usarlos.",
                        "The repository is public. This page grants no licence to copy, modify or "
                        "distribute it. Check permissions for each version, dependency and model before "
                        "use.",
                    ),
                ),
                (
                    t("Uso autorizado", "Authorised use"),
                    t(
                        "Trabaja solo con archivos y servicios que puedas utilizar y compartir. Respeta "
                        "los términos, tarifas y políticas de tus proveedores.",
                        "Use only files and services you are authorised to use and share. Respect "
                        "provider terms, fees and policies.",
                    ),
                ),
                (
                    t("Resultados y cambios", "Outputs and changes"),
                    t(
                        "KronCode está en desarrollo. La IA puede cometer errores. Valida el código, las "
                        "licencias y las órdenes antes de aprobarlas. Conserva respaldos. Publicaremos "
                        "aquí las revisiones con su fecha.",
                        "KronCode is in development. AI can make mistakes. Check code, licences and "
                        "commands before approval. Keep backups. We will date revisions here.",
                    ),
                ),
                (
                    t("Derechos", "Rights"),
                    t(
                        f"BLANDSKRON SpA tiene domicilio en {DOMICILIO}. Rige la legislación chilena sin "
                        "perjuicio de las normas imperativas y derechos del consumidor aplicables en tu "
                        "jurisdicción.",
                        f"BLANDSKRON SpA is domiciled at {DOMICILIO}. Chilean law applies subject to "
                        "mandatory rules and consumer rights in your jurisdiction.",
                    ),
                ),
            ],
            [contact, (t("Repositorio", "Repository"), repo)],
        ),
        "privacy": (
            t("Política de privacidad", "Privacy policy"),
            t(
                "KronCode para escritorio · BLANDSKRON SpA, Chile · 13 de diciembre de 2026. Alcance de "
                "la revisión del código fuente dc23348.",
                "KronCode desktop · BLANDSKRON SpA, Chile · 13 December 2026. Based on source revision "
                "dc23348.",
            ),
            privacy(t),
            [contact, security, (t("Privacidad del sitio", "Website privacy (Spanish)"), "/privacidad/")],
        ),
    }


def privacy(t):
    return [
        (
            t("En tu equipo", "On your device"),
            t(
                "Para abrir y editar proyectos, la aplicación lee archivos y rutas, busca texto y guarda "
                "cambios. SQLite conserva cuentas locales, preferencias, rutas, conversaciones, "
                "instrucciones, respuestas, sesiones del agente y resultados de herramientas. Los "
                "modelos se guardan como archivos. La interfaz usa cookies de sesión y CSRF y "
                "almacenamiento local para preferencias.",
                "To open and edit projects the app reads files and paths, searches text and saves "
                "changes. SQLite stores local accounts, preferences, paths, conversations, prompts, "
                "responses, agent sessions and tool results. Models are files. The interface uses "
                "session and CSRF cookies and local storage for preferences.",
            ),
        ),
        (
            t("Inferencia y secretos", "Inference and secrets"),
            t(
                "Con llama.cpp local, la inferencia ocurre en tu equipo. Al habilitar y elegir un "
                "servicio remoto, su operador puede recibir tu IP, modelo, parámetros, mensajes, "
                "historial y contexto incluido, como código o resultados de herramientas. La clave "
                "configurada se guarda en el llavero del sistema, con referencia e indicio en SQLite, y "
                "se envía para autenticar solicitudes al proveedor.",
                "With local llama.cpp, inference runs on your device. When you enable and select a "
                "remote service, its operator may receive your IP, model, parameters, messages, history "
                "and included context such as code or tool results. Configured keys use the OS keyring "
                "with a reference and hint in SQLite and are sent for provider authentication.",
            ),
        ),
        (
            t("Destinatarios y transferencias", "Recipients and transfers"),
            t(
                "OpenAI, Anthropic, Google Gemini u otros destinos configurados pueden procesar datos "
                "fuera de tu país. Revisa su ubicación, garantías de transferencia, uso para "
                "entrenamiento, conservación y opciones de borrado antes de conectar. Para evitar ese "
                "envío usa un modelo local y mantén la restricción local del proyecto.",
                "OpenAI, Anthropic, Google Gemini or other configured endpoints may process data abroad. "
                "Check location, transfer safeguards, training use, retention and deletion options "
                "before connecting. To avoid that transmission use a local model and keep the project's "
                "local restriction.",
            ),
        ),
        (
            t("Otras conexiones", "Other connections"),
            t(
                "Buscar o descargar modelos puede revelar IP, consultas, archivos solicitados y token, "
                "si corresponde, a Hugging Face o servidores de descarga. El descubrimiento de Ollama "
                "consulta su servicio. Los procesos autorizados pueden acceder a la red incluso con "
                "inferencia local. No identificamos un cliente MCP operativo en esta revisión. Revisa "
                "los permisos y destinos antes de activar futuras integraciones.",
                "Searching for or downloading models can disclose IP, queries, requested files and any "
                "applicable token to Hugging Face or download servers. Ollama discovery queries its "
                "service. Approved processes may access the network even with local inference. We found "
                "no operational MCP client in this revision. Check permissions and destinations before "
                "enabling future integrations.",
            ),
        ),
        (
            t("Registros y protección", "Logs and protection"),
            t(
                "El gestor consulta recursos de hardware. La auditoría local puede registrar usuario, "
                "IP, acción, descripción y fecha. No identificamos envío automático de telemetría de uso "
                "a BLANDSKRON en esta revisión. El filtrado de secretos en registros no cubre todo el "
                "contenido. Protege el equipo y las copias, usa destinos HTTPS de confianza y evita "
                "introducir secretos.",
                "The manager checks hardware resources. Local audit events can include user, IP, action, "
                "description and date. We found no automatic usage telemetry to BLANDSKRON in this "
                "revision. Log redaction does not cover all content. Secure your device and backups, use "
                "trusted HTTPS endpoints and keep secrets out of prompts.",
            ),
        ),
        (
            t("Conservación y eliminación", "Retention and deletion"),
            t(
                "No identificamos un plazo general de borrado automático. Puedes eliminar mensajes o "
                "chats. Para una limpieza completa cierra la aplicación, respalda lo necesario y elimina "
                "sus datos, modelos, configuración y registros locales, incluidas rutas personalizadas, "
                "y los datos del navegador. Revisa el llavero, revoca claves y gestiona por separado "
                "proyectos, respaldos y copias de proveedores. Desinstalar puede dejar datos.",
                "We found no general automatic expiry. You can delete messages or chats. For full "
                "cleanup close the app, back up what you need and remove its local data, models, "
                "settings and logs including custom locations, plus browser data. Check the keyring, "
                "revoke keys and separately manage projects, backups and provider copies. Uninstalling "
                "may leave data.",
            ),
        ),
        (
            t("Cuando nos escribes", "When you contact us"),
            t(
                f"BLANDSKRON SpA, con domicilio en {DOMICILIO}, es responsable del correo y contenido "
                "que nos envías voluntariamente. "
                "Los usamos para responder sobre la base de tu consentimiento o para prestar el soporte "
                "contratado, según corresponda. Sin contacto no podremos responder. El servicio de "
                "correo procesa los mensajes. El criterio de conservación es la atención del caso y las "
                "obligaciones legales aplicables. GitHub gestiona los reportes públicos según su política.",
                f"BLANDSKRON SpA, {DOMICILIO}, controls the email address and content you voluntarily "
                "send us. We use "
                "them to reply based on consent or provide contracted support as applicable. Without "
                "contact details we cannot reply. The email service processes messages. Retention "
                "depends on case resolution and applicable legal obligations. GitHub handles public "
                "reports under its policy.",
            ),
        ),
        (
            t("Tus derechos", "Your rights"),
            t(
                "Escríbenos indicando tu solicitud y un medio de respuesta. Podemos verificar tu "
                "identidad. Conforme a la Ley 19.628 modificada por la Ley 21.719 y al RGPD cuando "
                "aplique, puedes solicitar acceso, rectificación, supresión, oposición, bloqueo o "
                "limitación y portabilidad según proceda. Puedes retirar el consentimiento sin afectar "
                "el tratamiento previo y reclamar ante la Agencia de Protección de Datos Personales o la "
                "autoridad competente. Para datos enviados directamente a terceros, contacta también al "
                "destinatario.",
                "Email us your request and a reply address. We may verify identity. Under Chilean Law "
                "19,628 as amended by Law 21,719 and the GDPR where applicable, you may request access, "
                "correction, erasure, objection, blocking or restriction and portability as appropriate. "
                "You may withdraw consent without affecting prior processing and complain to the Chilean "
                "Data Protection Agency or competent authority. For data sent directly to third parties "
                "also contact the recipient.",
            ),
        ),
    ]
