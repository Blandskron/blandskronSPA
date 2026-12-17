# BLANDSKRON.cl · Aplicación Django (`web/`)

Aplicación web comercial de **BLANDSKRON SpA** (`https://blandskron.cl`), construida con **Python 3.13** y **Django 6.0.11**.

Secciones especiales: la [guía de KronCode](docs/kroncode/README.md) cubre la auditoría de privacidad, los enlaces de las tiendas y la sincronización de versiones. La [guía de BEAIF](docs/beaif/README.md) cubre las decisiones, la versión en inglés y la generación de documentos. El roadmap vigente es la [Etapa 1 de posicionamiento orgánico](docs/etapa-1/README.md).

## Estructura

- [`config/`](config/settings.py): configuración por entorno, rutas raíz, middleware CSP estricta y redirección `www` → canónico ([`config/security.py`](config/security.py)), validación E.164 de WhatsApp ([`config/whatsapp.py`](config/whatsapp.py)), context processor `SITIO` ([`config/context_processors.py`](config/context_processors.py)) y WSGI/ASGI.
- `apps/core/`: portada (`/`), `/empresa/`, `/cultura/` (cultura organizacional y modelo laboral; textos en [`apps/core/cultura.py`](apps/core/cultura.py), sin horarios, beneficios ni vacantes no aprobados), páginas legales (`/privacidad/`, `/terminos/`, `/accesibilidad/`), manejadores `403`/`404`/`500` (autónoma sin BD) y `503`, SEO JSON-LD ([`apps/core/seo.py`](apps/core/seo.py)), archivos técnicos (`/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/humans.txt`, `/.well-known/security.txt`), redirecciones `301` de rutas `.html` legadas y guía visual `/_cota/` (solo con `DEBUG=True`).
- `apps/servicios/`: contenido estructurado ([`apps/servicios/content.py`](apps/servicios/content.py)) con las 8 soluciones, arquitectura Agente + RAG, 6 industrias, 4 modelos TI y 7 plataformas de Blandskron Lab; vistas `/servicios/`, `/servicios/<slug>/` y `/tecnologia-propia/`.
- `apps/products/`: KronCode (`/kroncode`), KronFlow (`/kronflow`) y KronPlan (`/kronplan`), bilingües con su versión `/en/`, con el catálogo de productos y la sincronización de versiones (`python -m apps.products.releases`).
- `apps/beaif/`: BEAIF en `/beaif/` y `/en/beaif/`, con contenido en `content.py` y `content_en.py`.
- `guias/`: fuentes HTML y CSS de las tres guías descargables de la portada y de los documentos de BEAIF (`guias/beaif/`). [`guias/generar.py`](guias/generar.py) produce los archivos con los tokens del sitio: genera en `static/guias/` los PDF de las guías y en `static/beaif/` los PDF, DOCX y XLSX de BEAIF.
- `apps/casos/`: modelo `Caso` con restricción `publicado ⇒ autorizado_por_cliente`, admin y vistas `/casos/` y `/casos/<slug>/` (`404` y sección oculta en portada mientras haya `< 2` casos publicados).
- `apps/contacto/`: modelo `Lead` con admin y exportación CSV UTF-8 con BOM sanitizada, `ContactoForm` con anti-spam ([`services.py`](apps/contacto/services.py)), vistas PRG `/contacto/` y `/contacto/gracias/`, correos SMTP tolerantes a fallos ([`emails.py`](apps/contacto/emails.py); el acuse integra el logo y el separador de `apps/contacto/assets/` y toma los colores de `tokens.css`) y comando `purgar_leads` (retención 24 meses).
- `templates/`, `static/`, `tests/e2e/` y `docs/`: plantillas HTML semánticas, CSS por capas ([`static/css/tokens.css`](static/css/tokens.css), [`static/css/base.css`](static/css/base.css), [`static/css/components.css`](static/css/components.css), [`static/css/pages.css`](static/css/pages.css)), fuentes WOFF2 autohospedadas ([`static/fonts/README.md`](static/fonts/README.md)), sprite SVG ([`static/icons/sprite.svg`](static/icons/sprite.svg)), activos de marca (incluida `static/brand/social.png`), suite Playwright + axe-core, auditoría [`docs/accesibilidad.md`](docs/accesibilidad.md) y checklist [`docs/despliegue.md`](docs/despliegue.md).

## Requisitos y entorno local (Windows 11 / Linux / macOS)

1. Crear el entorno virtual con Python 3.13 dentro de `web/.venv`:

   ```powershell
   Set-Location web
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install --upgrade pip
   .\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
   ```

   *(En Windows 11 usa siempre `.\.venv\Scripts\python.exe -m <módulo>` en lugar de `pip.exe`, `pytest.exe` o `ruff.exe` directos para evitar bloqueos de Control inteligente de aplicaciones).*

2. Copiar [`example.local.env`](example.local.env) a `.env`. Trae los valores de desarrollo local (`DJANGO_DEBUG=true` y `DJANGO_SECURE_SSL_REDIRECT=false`). Para producción se parte desde [`example.env`](example.env):

   ```powershell
   Copy-Item example.local.env .env
   ```

3. Ejecutar migraciones y levantar el servidor de desarrollo:

   ```powershell
   .\.venv\Scripts\python.exe manage.py migrate
   .\.venv\Scripts\python.exe manage.py runserver
   ```

   Con `DJANGO_DEBUG=true`, la guía visual está en `http://127.0.0.1:8000/_cota/`. Los correos se muestran en la terminal, sin SMTP real, porque `example.local.env` usa el backend de consola.

## Variables de entorno principales

Definidas en [`example.env`](example.env) y validadas en [`config/settings.py`](config/settings.py):

| Variable | Descripción | Valor por defecto |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | Clave criptográfica (obligatoria cuando `DJANGO_DEBUG=false`). | Generada efímera solo en `DEBUG`/tests |
| `DJANGO_DEBUG` | Modo de depuración (`true` / `false`). | `false` |
| `DJANGO_ALLOWED_HOSTS` | Lista de hosts permitidos separados por coma. | `""` (obligatoria si `DEBUG=false`) |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Orígenes HTTPS de confianza separados por coma. | `""` |
| `DJANGO_SECURE_SSL_REDIRECT` | Redirección HTTPS y cabeceras HSTS en producción. | `true` |
| `DJANGO_USE_PROXY_SSL_HEADER` | Reconoce HTTPS mediante `X-Forwarded-Proto` cuando hay un proxy delante. | `true` |
| `DJANGO_TRUST_PROXY_IP_HEADERS` | Usa la IP informada por el proxy. Actívala solo con un proxy confiable que sobrescriba esas cabeceras. | `false` |
| `DJANGO_ADMIN_LOGIN_MAX_ATTEMPTS` | Intentos fallidos permitidos en el acceso al panel. | `5` |
| `DJANGO_ADMIN_LOGIN_WINDOW_SECONDS` | Ventana de bloqueo del acceso al panel, en segundos. | `900` |
| `DJANGO_CACHE_DIR` | Carpeta de la caché compartida entre procesos. | `.cache` |
| `DJANGO_LOG_LEVEL` | Nivel de registro de la aplicación. | `INFO` |
| `DJANGO_ADMIN_PATH` | Ruta relativa del panel de administración (nunca `admin` ni rutas públicas). | `panel-bsk` |
| `DJANGO_DB_PATH` | Ruta relativa o absoluta del archivo SQLite. | `db.sqlite3` |
| `SITE_URL` | URL canónica pública sin `www`. | `https://blandskron.cl` |
| `SITE_NOINDEX` | Fuerza `noindex, nofollow` en entornos de staging. | `false` |
| `CONTACT_EMAIL_PUBLIC` | Correo comercial visible en el sitio. | `contacto@blandskron.com` |
| `CONTACT_NOTIFY_EMAIL` | Destinatario interno de notificaciones de leads y de las respuestas al acuse. Si coincide con el remitente, las respuestas van a `CONTACT_EMAIL_PUBLIC`. | Igual a `DEFAULT_FROM_EMAIL` |
| `BLANDSKRON_WHATSAPP` | Número en formato E.164 (`+569XXXXXXXX`); vacío oculta WhatsApp. | `""` |
| `POLITICA_PRIVACIDAD_VERSION` | Versión vigente registrada en el consentimiento del lead. | `2026-12` |
| `EMAIL_BACKEND` | Backend de correo de Django (consola en desarrollo). | SMTP |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_SSL`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`, `EMAIL_SUBJECT_PREFIX`, `EMAIL_TIMEOUT` | Configuración SMTP del hosting (con puerto `465` se fuerza SSL). | Ver [`example.env`](example.env) |

## Calidad y pruebas

Ejecutar desde `web/`:

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py -m ruff check .
& $py -m ruff format --check .
& $py manage.py check --deploy
& $py manage.py makemigrations --check --dry-run
& $py manage.py collectstatic --noinput
& $py -m pytest apps
& $py -m pytest tests/e2e
```

## Guías en PDF

Los textos viven en [`guias/`](guias/generar.py) y los PDF se versionan en `static/guias/`. Después de editar una guía, `tokens.css` o las fuentes, vuelve a generarlas y revisa el resultado:

```powershell
.\.venv\Scripts\python.exe guias\generar.py guias
```

Para BEAIF usa `guias\generar.py beaif [códigos]`. El procedimiento está en la [guía de BEAIF](docs/beaif/README.md#generar-y-revisar).

El comando avisa si el contenido de una hoja no cabe. La guía de adopción menciona productos y fechas de Anthropic, OpenAI y Google: revísala cada trimestre y actualiza la edición de la portada en `guias/base.html`.

## Despliegue

Consulta la guía completa paso a paso para **Docker** y **cPanel / Phusion Passenger** (incluyendo `passenger_wsgi.py`, `migrate`, `collectstatic`, `createsuperuser`, cron mensual de `purgar_leads` y verificación postlanzamiento) en [`docs/despliegue.md`](docs/despliegue.md).
