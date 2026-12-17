"""Contenido contrastado con Blandskron/KronPlan (17-12-2026): README, CHANGELOG, SECURITY, CONTRIBUTING,
docs/PRODUCT, docs/ARCHITECTURE y docs/SECURITY. Versión declarada 1.0.1 en pyproject.toml. Licencia MIT
verificada por la API. Las releases v1.0.0 y v1.0.1 siguen en borrador, así que la instantánea está vacía."""

from config.context_processors import COMUNA, DIRECCION

DOMICILIO = f"{DIRECCION}, {COMUNA}, Chile"


def content(lang):
    def t(es, en):
        return en if lang == "en" else es

    repo = "https://github.com/Blandskron/KronPlan"
    src = repo + "/blob/main/"
    pages = "https://blandskron.github.io/KronPlan/"
    contact = ("contacto@blandskron.com", "mailto:contacto@blandskron.com")
    issues = ("GitHub Issues", repo + "/issues")
    advisory = (t("Reporte privado en GitHub", "Private report on GitHub"), repo + "/security/advisories/new")
    releases = ("GitHub Releases", repo + "/releases")
    install = (t("Guía de instalación", "Installation guide"), repo + "#instalar-kronplan")
    demo = (t("Demostración en GitHub Pages", "Demo on GitHub Pages"), pages)
    return {
        "": (
            t("Voten en privado. Revelen juntos.", "Vote in private. Reveal together."),
            t(
                "Planning poker open source en tiempo real. Comparte una sala con tu equipo, cada "
                "persona elige su carta sin ver las demás y comparan las estimaciones al revelarlas.",
                "Open-source real-time planning poker. Share a room with your team, everyone picks a "
                "card without seeing the others, and you compare estimates when you reveal them.",
            ),
            [
                (
                    t("Votos privados hasta el reveal", "Private votes until the reveal"),
                    t(
                        "El servidor oculta los valores ajenos hasta que quien facilita revela las "
                        "cartas. Cada persona ve su propia carta y quién ya votó.",
                        "The server hides everyone else's values until the facilitator reveals the "
                        "cards. Each person sees their own card and who has already voted.",
                    ),
                ),
                (
                    t("Invitados sin cuenta", "Guests without an account"),
                    t(
                        "Solo quien facilita necesita cuenta. El equipo entra con el enlace de la sala y "
                        "un nombre, y puede elegir mascota y color.",
                        "Only the facilitator needs an account. The team joins with the room link and a "
                        "name, and can pick a mascot and a colour.",
                    ),
                ),
                (
                    t("Historias o estimación libre", "Stories or free estimation"),
                    t(
                        "Prepara una cola de historias, guarda la estimación de cada una y pasa a la "
                        "siguiente sin recargar, o vota sin historia. Baraja corta de ocho cartas o "
                        "larga de trece.",
                        "Queue up stories, save each estimate and move on without reloading, or vote "
                        "without a story. A short eight-card deck or a long thirteen-card one.",
                    ),
                ),
                (
                    t("Tiempo real en tu infraestructura", "Real time on your infrastructure"),
                    t(
                        "Django, Channels y Daphne sincronizan la mesa por WebSocket. Se despliega con "
                        "PostgreSQL y Redis, o con SQLite para probar en local.",
                        "Django, Channels and Daphne keep the table in sync over WebSocket. Deploy it with "
                        "PostgreSQL and Redis, or with SQLite to try it locally.",
                    ),
                ),
            ],
            [
                (t("Código en GitHub", "Source on GitHub"), repo),
                demo,
            ],
        ),
        "download": (
            t("Instalación", "Install"),
            t(
                "KronPlan se distribuye como código fuente. La versión declarada es la 1.0.1 y requiere "
                "Python 3.12 o posterior.",
                "KronPlan ships as source code. The declared version is 1.0.1 and it requires Python "
                "3.12 or later.",
            ),
            [
                (
                    t("Desarrollo local con SQLite", "Local development with SQLite"),
                    t(
                        "Clona el repositorio, crea un entorno virtual, instala «requirements-dev.txt», "
                        "aplica las migraciones y ejecuta «runserver». Sin Redis, el canal en memoria "
                        "sirve para un solo proceso.",
                        "Clone the repository, create a virtual environment, install "
                        "“requirements-dev.txt”, apply the migrations and run “runserver”. Without Redis, "
                        "the in-memory channel layer serves a single process.",
                    ),
                ),
                (
                    t("PostgreSQL y Redis con Docker Compose", "PostgreSQL and Redis with Docker Compose"),
                    t(
                        "Define una clave secreta temporal y ejecuta «docker compose up --build -d». Las "
                        "credenciales de ejemplo de Compose son solo para desarrollo local.",
                        "Set a temporary secret key and run “docker compose up --build -d”. The sample "
                        "Compose credentials are for local development only.",
                    ),
                ),
                (
                    t("Despliegue", "Deployment"),
                    t(
                        "Usa un servidor ASGI con soporte WebSocket, PostgreSQL y Redis. Con "
                        "«DJANGO_DEBUG=False» son obligatorias una clave secreta propia y los hosts "
                        "permitidos.",
                        "Use an ASGI server with WebSocket support, PostgreSQL and Redis. With "
                        "“DJANGO_DEBUG=False”, your own secret key and the allowed hosts are required.",
                    ),
                ),
            ],
            [install, ("CHANGELOG.md", src + "CHANGELOG.md"), releases],
        ),
        "docs": (
            t("Documentación", "Documentation"),
            t(
                "Producto, arquitectura, seguridad y sistema de diseño de KronPlan.",
                "KronPlan product, architecture, security and design system.",
            ),
            [
                (
                    t("Arquitectura", "Architecture"),
                    t(
                        "Un monolito Django con dos aplicaciones: cuentas y salas. El servidor es la "
                        "fuente de verdad. Daphne sirve ASGI y Redis distribuye los eventos de la sala "
                        "entre procesos.",
                        "A Django monolith with two apps: accounts and rooms. The server is the source of "
                        "truth. Daphne serves ASGI and Redis distributes room events across processes.",
                    ),
                ),
                (
                    t("Roles", "Roles"),
                    t(
                        "Quien facilita crea la sala, activa historias, revela, reinicia, cambia la "
                        "baraja y puede expulsar participantes. Los invitados entran, votan y cambian su "
                        "voto antes del reveal.",
                        "The facilitator creates the room, activates stories, reveals, resets, switches "
                        "the deck and can remove participants. Guests join, vote and change their vote "
                        "before the reveal.",
                    ),
                ),
                (
                    t("Interfaz", "Interface"),
                    t(
                        "Plantillas de Django, CSS y JavaScript nativo con tokens de KronDesignSystem y "
                        "fuentes locales. Temas claro, oscuro y sistema, y una mesa adaptada al teléfono.",
                        "Django templates, CSS and native JavaScript with KronDesignSystem tokens and "
                        "local fonts. Light, dark and system themes, and a table adapted to phones.",
                    ),
                ),
            ],
            [
                ("README", repo + "#readme"),
                (t("Producto", "Product"), src + "docs/PRODUCT.md"),
                (t("Arquitectura", "Architecture"), src + "docs/ARCHITECTURE.md"),
                (t("Decisiones", "Decisions"), src + "docs/DECISIONS.md"),
                (t("Pruebas", "Testing"), src + "docs/TESTING.md"),
                (t("Contribuir", "Contributing"), src + "CONTRIBUTING.md"),
            ],
        ),
        "support": (
            t("Soporte", "Support"),
            t(
                "Usa GitHub Issues para errores y propuestas públicas. Para implementar KronPlan en tu "
                "empresa, escríbenos.",
                "Use GitHub Issues for public bugs and proposals. To roll out KronPlan in your company, "
                "email us.",
            ),
            [
                (
                    t("¿Cómo reporto un error?", "How do I report a bug?"),
                    t(
                        "Abre un issue con la versión o el commit y los pasos para reproducirlo. No "
                        "publiques cookies, enlaces de salas ni datos reales de participantes.",
                        "Open an issue with the version or commit and the steps to reproduce it. Do not "
                        "publish cookies, room links or real participant data.",
                    ),
                ),
                (
                    t("¿Puedo probarlo sin instalarlo?", "Can I try it without installing it?"),
                    t(
                        "La demostración de GitHub Pages muestra una ronda de ejemplo con cartas "
                        "ficticias. Para una sesión real necesitas el enlace de una sala en una "
                        "instancia de KronPlan.",
                        "The GitHub Pages demo shows a sample round with fictional cards. For a real "
                        "session you need a room link on a KronPlan instance.",
                    ),
                ),
                (
                    t("¿Ayudan a implementarlo?", "Can you help us implement it?"),
                    t(
                        "Sí. Acompañamos la instalación y el despliegue en tu infraestructura como parte "
                        "de nuestros servicios.",
                        "Yes. We support installation and deployment on your infrastructure as part of "
                        "our services.",
                    ),
                ),
            ],
            [issues, contact, (t("Agenda una reunión", "Book a meeting"), "/contacto/")],
        ),
        "security": (
            t("Seguridad", "Security"),
            t(
                "Reporta vulnerabilidades de KronPlan de forma privada mediante GitHub.",
                "Report KronPlan vulnerabilities privately through GitHub.",
            ),
            [
                (
                    t("Reporte responsable", "Responsible disclosure"),
                    t(
                        "Usa el formulario privado de GitHub con la versión o el commit, los pasos para "
                        "reproducirlo y el impacto. No abras un issue público. Respondemos en un plazo de "
                        "5 días hábiles.",
                        "Use GitHub's private form with the version or commit, the steps to reproduce it "
                        "and the impact. Do not open a public issue. We reply within 5 business days.",
                    ),
                ),
                (
                    t("Qué protegemos", "What we protect"),
                    t(
                        "Sobre todo, el voto antes del reveal. También las acciones de facilitación, la "
                        "identidad de cada participante y el acceso a salas ajenas. El enlace de la sala "
                        "funciona como invitación: compártelo por un canal privado.",
                        "Above all, the vote before the reveal. Also facilitator actions, each "
                        "participant's identity and access to other rooms. The room link works as an "
                        "invitation: share it over a private channel.",
                    ),
                ),
                (
                    t("Versiones con soporte", "Supported versions"),
                    t(
                        "Solo la serie 1.0.x recibe arreglos. No hay ramas de mantenimiento.",
                        "Only the 1.0.x series receives fixes. There are no maintenance branches.",
                    ),
                ),
            ],
            [
                advisory,
                ("SECURITY.md", src + "SECURITY.md"),
                (t("Controles de la aplicación", "Application controls"), src + "docs/SECURITY.md"),
            ],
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
                "Condiciones de BLANDSKRON SpA para KronPlan · 17 de diciembre de 2026.",
                "BLANDSKRON SpA terms for KronPlan · 17 December 2026.",
            ),
            [
                (
                    t("Licencia", "Licence"),
                    t(
                        "KronPlan se distribuye bajo la licencia MIT. Puedes usarlo, modificarlo y "
                        "redistribuirlo conservando el aviso de copyright y la licencia.",
                        "KronPlan is distributed under the MIT License. You may use, modify and "
                        "redistribute it as long as you keep the copyright notice and the licence.",
                    ),
                ),
                (
                    t("Tu instancia", "Your instance"),
                    t(
                        "Quien despliega KronPlan responde por su configuración: clave secreta, hosts "
                        "permitidos, HTTPS, PostgreSQL y Redis. No expongas Redis a internet.",
                        "Whoever deploys KronPlan is responsible for its configuration: secret key, "
                        "allowed hosts, HTTPS, PostgreSQL and Redis. Do not expose Redis to the internet.",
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
            [("LICENSE", src + "LICENSE"), contact],
        ),
        "privacy": (
            t("Privacidad", "Privacy"),
            t(
                "KronPlan · BLANDSKRON SpA, Chile · 17 de diciembre de 2026. Según la documentación de "
                "la versión 1.0.1.",
                "KronPlan · BLANDSKRON SpA, Chile · 17 December 2026. Based on the 1.0.1 documentation.",
            ),
            [
                (
                    t("Quién responde por los datos", "Who is responsible for the data"),
                    t(
                        "KronPlan se instala en tu infraestructura. Quien opera la instancia decide qué "
                        "datos trata y responde por ellos ante sus usuarios. BLANDSKRON SpA no opera tu "
                        "instancia.",
                        "KronPlan runs on your infrastructure. Whoever operates the instance decides which "
                        "data it processes and is accountable to its users. BLANDSKRON SpA does not "
                        "operate your instance.",
                    ),
                ),
                (
                    t("Qué datos trata", "What data it processes"),
                    t(
                        "Las cuentas de quienes facilitan, las salas e historias, los nombres, mascotas y "
                        "colores de los invitados, los votos y una cookie de sesión que identifica a cada "
                        "invitado en su sala.",
                        "Facilitator accounts, rooms and stories, guest names, mascots and colours, the "
                        "votes and a session cookie that identifies each guest in their room.",
                    ),
                ),
                (
                    t("Servicios que configuras", "Services you configure"),
                    t(
                        "La aplicación sirve sus fuentes e iconos de forma local. Si añades correo, "
                        "alojamiento u otros servicios a tu despliegue, revisa sus políticas y "
                        "transferencias internacionales.",
                        "The app serves its fonts and icons locally. If you add email, hosting or other "
                        "services to your deployment, review their policies and international transfers.",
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
                (t("Controles de seguridad", "Security controls"), src + "docs/SECURITY.md"),
                contact,
                (t("Privacidad del sitio", "Website privacy (Spanish)"), "/privacidad/"),
            ],
        ),
    }
