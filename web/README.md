# BLANDSKRON.cl · Aplicación Django (`web/`)

Aplicación web comercial de **BLANDSKRON SpA** (`blandskron.cl`), construida con **Python 3.13** y **Django 6.0.11**.

## Estructura

- [`config/`](config/settings.py): configuración por entorno, rutas raíz, middleware CSP estricta ([`config/security.py`](config/security.py)) y WSGI/ASGI.
- `apps/core/`: filtros de enlaces ([`apps/core/links.py`](apps/core/links.py)), etiquetas de formulario accesible y guía visual `/_cota/` (solo con `DEBUG=True`). *Pendiente (E4/E6):* portada, empresa, páginas legales, errores y SEO técnico.
- `apps/servicios/`: *pendiente (E4)*; catálogo de las 8 soluciones, arquitectura Agente + RAG, industrias, modelos TI y plataformas de Blandskron Lab.
- `apps/casos/`: *pendiente (BSK-048)*; modelo `Caso`, admin y vistas condicionales (`≥ 2` casos publicados y autorizados).
- `apps/contacto/` (**operativa**): modelo `Lead` con admin y exportación CSV, `ContactoForm` con anti-spam ([`services.py`](apps/contacto/services.py)), vistas PRG `/contacto/` y `/contacto/gracias/`, correos SMTP tolerantes a fallos ([`emails.py`](apps/contacto/emails.py)) y comando `purgar_leads`.
- [`config/whatsapp.py`](config/whatsapp.py) y [`config/context_processors.py`](config/context_processors.py): validación E.164 y datos globales `SITIO` (incluye `whatsapp_url` para el botón flotante).
- `templates/` y `static/`: plantillas HTML semánticas, CSS por capas ([`static/css/tokens.css`](static/css/tokens.css), [`static/css/base.css`](static/css/base.css), [`static/css/components.css`](static/css/components.css)), fuentes WOFF2 autohospedadas ([`static/fonts/README.md`](static/fonts/README.md)), sprite SVG ([`static/icons/sprite.svg`](static/icons/sprite.svg)) y activos de marca.

## Requisitos y entorno local (Windows 11 / Linux / macOS)

1. Crear el entorno virtual con Python 3.13 dentro de `web/.venv`:

   ```powershell
   Set-Location web
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install --upgrade pip
   .\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
   ```

   *(En Windows 11 usa siempre `.\.venv\Scripts\python.exe -m <módulo>` en lugar de `pip.exe`, `pytest.exe` o `ruff.exe` directos para evitar bloqueos de Control inteligente de aplicaciones).*

2. Copiar [`example.env`](example.env) a `.env` y ajustar valores locales (para desarrollo local activa `DJANGO_DEBUG=true`):

   ```powershell
   Copy-Item example.env .env
   ```

3. Ejecutar migraciones y levantar el servidor de desarrollo:

   ```powershell
   .\.venv\Scripts\python.exe manage.py migrate
   .\.venv\Scripts\python.exe manage.py runserver
   ```

   Con `DJANGO_DEBUG=true`, la guía visual de referencia está disponible en `http://127.0.0.1:8000/_cota/` y el formulario en `http://127.0.0.1:8000/contacto/`. Para ver los correos en la terminal sin SMTP real, define `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend` en `.env`.

## Variables de entorno principales

Definidas en [`example.env`](example.env) y validadas en [`config/settings.py`](config/settings.py):

| Variable | Descripción | Valor por defecto |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Clave criptográfica (obligatoria cuando `DJANGO_DEBUG=false`). | Generada efímera solo en `DEBUG`/tests |
| `DJANGO_DEBUG` | Modo de depuración (`true` / `false`). | `false` |
| `DJANGO_ALLOWED_HOSTS` | Lista de hosts permitidos separados por coma. | `""` (obligatoria si `DEBUG=false`) |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Orígenes HTTPS de confianza separados por coma. | `""` |
| `DJANGO_SECURE_SSL_REDIRECT` | Redirección HTTPS y cabeceras HSTS en producción. | `true` |
| `DJANGO_ADMIN_PATH` | Ruta relativa del panel de administración (nunca `admin` ni rutas públicas). | `panel-bsk` |
| `DJANGO_DB_PATH` | Ruta relativa o absoluta del archivo SQLite. | `db.sqlite3` |
| `SITE_URL` | URL canónica pública sin `www`. | `https://blandskron.cl` |
| `SITE_NOINDEX` | Fuerza `noindex, nofollow` en entornos de staging. | `false` |
| `CONTACT_EMAIL_PUBLIC` | Correo comercial visible en el sitio. | `contacto@blandskron.com` |
| `CONTACT_NOTIFY_EMAIL` | Destinatario interno de notificaciones de leads. | Igual a `DEFAULT_FROM_EMAIL` |
| `BLANDSKRON_WHATSAPP` | Número en formato E.164 (`+569XXXXXXXX`); vacío oculta WhatsApp. | `""` |
| `POLITICA_PRIVACIDAD_VERSION` | Versión vigente registrada en el consentimiento del lead. | `2026-12` |
| `EMAIL_BACKEND` | Backend de correo de Django (consola en desarrollo). | SMTP |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_SSL`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`, `EMAIL_SUBJECT_PREFIX`, `EMAIL_TIMEOUT` | Configuración SMTP del hosting (con puerto `465` se fuerza SSL). | Ver [`example.env`](example.env) |

## Calidad y pruebas

Ejecutar desde `web/`:

Sin `.env`, los comandos de gestión exigen `DJANGO_SECRET_KEY` y `DJANGO_ALLOWED_HOSTS`; para `makemigrations`, `collectstatic` o `runserver` locales basta `DJANGO_DEBUG=true`. `check --deploy` debe correr con valores de producción de ejemplo (única advertencia permitida: `security.W021`).

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py -m ruff check .
& $py -m ruff format --check .
& $py manage.py check --deploy
& $py manage.py makemigrations --check --dry-run
& $py manage.py collectstatic --noinput
& $py manage.py test
& $py -m pytest
```

## Despliegue

- **cPanel / Phusion Passenger:** usar [`passenger_wsgi.py`](passenger_wsgi.py) apuntando a `config.wsgi:application`, configurar variables de entorno fuera del `document root`, y ejecutar `migrate` y `collectstatic --noinput`.
- **Retención de datos (`D-09`):** programar `python manage.py purgar_leads` (por ejemplo, un cron mensual en cPanel); anonimiza los leads `descartado` sin cambios en 24 meses (`--meses` para otro plazo).
- **Docker:** desde la raíz del repositorio ([`../Dockerfile`](../Dockerfile) y [`../docker-compose.yml`](../docker-compose.yml)), crear `web/.env` y ejecutar `docker compose up --build` (expone `127.0.0.1:8000`).
