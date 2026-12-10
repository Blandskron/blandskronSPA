# Instrucciones para agentes · BLANDSKRON.cl

## Propósito

Sitio comercial corporativo de **BLANDSKRON SpA** (`blandskron.cl`), construido en **Django 6.0** y **Python 3.13** dentro de [`web/`](web/README.md). Presentará las 8 líneas de solución corporativas, arquitectura Agente + RAG, industrias, modelos de prestación TI, plataformas propias de Blandskron Lab y captación comercial de reuniones con registro en base de datos y notificación por SMTP.

**Estado (2026-12-10):** todas las épicas de implementación (E1 sistema visual v2, E2 base Django, E3 plantillas/componentes, E4 portada y páginas interiores, E5 contacto/SMTP/WhatsApp, E6 SEO/redirecciones/WCAG/rendimiento, E7 QA/E2E+axe y E9 limpieza) están completas en `main`. Solo restan las tarjetas `[DUEÑO]` de despliegue (`BSK-080..082`) y cierres administrativos (`BSK-001/003/004`). El sitio estático anterior se conserva en el tag `vanilla-final`.

No confundir con `blandskron.com` (sitio personal del fundador Bastián Landskron).

## Lectura prioritaria

1. [`roadmap/README.md`](roadmap/README.md) — Resumen ejecutivo, flujo de trabajo y definición de hecho.
2. [`roadmap/07-decisiones.md`](roadmap/07-decisiones.md) — Decisiones confirmadas del dueño (`D-01`..`D-15`, máxima prioridad).
3. [`roadmap/06-kanban.md`](roadmap/06-kanban.md) — Tablero kanban activo y registro histórico.
4. [`roadmap/03-design-system.md`](roadmap/03-design-system.md) — Sistema visual **Blandskron Corporativo v2** (Manual de marca v1.0).
5. [`roadmap/04-arquitectura-django.md`](roadmap/04-arquitectura-django.md) — Estructura, rutas, modelos, configuración y seguridad CSP.
6. [`roadmap/05-contenido.md`](roadmap/05-contenido.md) — Textos oficiales de portada y páginas interiores.
7. [`web/README.md`](web/README.md) — Puesta en marcha local, variables de entorno, pruebas y despliegue.

## Stack

- **Backend:** Python 3.13, Django 6.0.11, SQLite (`DJANGO_DB_PATH`), SMTP, Gunicorn / Phusion Passenger ([`web/passenger_wsgi.py`](web/passenger_wsgi.py)).
- **Frontend:** HTML semántico de plantillas Django, CSS nativo por capas (`@layer tokens, base, components, pages`) sin hexadecimales fuera de [`web/static/css/tokens.css`](web/static/css/tokens.css), JavaScript progresivo sin dependencias externas, fuentes WOFF2 autohospedadas (`Manrope`, `Inter`, `IBM Plex Mono`) y WhiteNoise con caché inmutable.
- **Calidad y CI:** `ruff`, `pytest`, `pytest-django`, `pytest-playwright`, `axe-playwright-python` y GitHub Actions ([`.github/workflows/django.yml`](.github/workflows/django.yml)).

## Límites y reglas firmes

- **Secretos:** nunca leas, imprimas, copies ni commitees archivos `.env`, `*.sqlite3` ni credenciales. Usa [`web/example.env`](web/example.env) únicamente como inventario de variables con valores ficticios.
- **Producción:** nunca despliegues ni modifiques cPanel, DNS o servidores productivos; las tarjetas marcadas `[DUEÑO]` las ejecuta o aprueba Bastián.
- **CSP estricta:** cero estilos `style="..."` en línea, cero manejadores `on*="..."` en plantillas y cero CDN externos (como Google Fonts CDN).
- **Contenido verificable:** no publicar métricas inventadas ni marcadores en borrador (`[...]`). La sección Casos permanece oculta mientras haya menos de 2 casos reales publicados y autorizados en base de datos (`D-03`).
- **Git:** trabajo directo sobre `main` incluyendo en cada commit el tráiler `Co-authored-by` del agente que lo escribió (Gemini: `Co-authored-by: gemini-cli <218195315+gemini-cli@users.noreply.github.com>`; Claude: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`) (`D-15`). El sitio vanilla (Vite) se retiró en `BSK-090` y vive solo en el tag `vanilla-final`; no lo restaures en `main`.

## Comandos reales (desde `web/`)

> **Nota para Windows 11:** Control inteligente de aplicaciones puede bloquear ejecutables wrapper sin firmar en `.venv\Scripts\*.exe` (`pip.exe`, `pytest.exe`, `ruff.exe`). Invoca siempre las herramientas a través del intérprete firmado `.\.venv\Scripts\python.exe -m <módulo>`.

```powershell
Set-Location web
$py = ".\.venv\Scripts\python.exe"

& $py -m ruff check .
& $py -m ruff format --check .
& $py manage.py check --deploy
& $py manage.py makemigrations --check --dry-run
& $py manage.py collectstatic --noinput
& $py manage.py test
& $py -m pytest
& $py -m pytest tests/e2e
```

Con Docker desde la raíz del repositorio:

```powershell
docker compose up --build
```

## Definición de hecho

Toda tarea de código debe cumplir antes de cerrarse:

1. `python manage.py check --deploy` sin errores con configuración de ejemplo (única advertencia permitida y documentada: `security.W021` por `SECURE_HSTS_PRELOAD=False`).
2. `python -m ruff check .` y `python -m ruff format --check .` sin errores.
3. `python manage.py makemigrations --check --dry-run` sin migraciones pendientes.
4. `python manage.py test` y `python -m pytest` en verde.
5. Si se tocaron estáticos, `python manage.py collectstatic --noinput` exitoso y `web/staticfiles/` fuera de Git.
6. Cero colores hexadecimales fuera de [`web/static/css/tokens.css`](web/static/css/tokens.css), cero estilos en línea y cero enlaces Markdown rotos.
7. Revisión visual en modo claro y modo oscuro (`320`, `390`, `768`, `1024` y `1440` px) cuando hay cambios de interfaz.
