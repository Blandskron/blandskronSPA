# 04 · Arquitectura Django de blandskron.cl

## 1. Stack

| Pieza | Versión o elección | Nota |
| --- | --- | --- |
| Python | 3.13 | Igual que el .com. |
| Django | 6.0.x (fijar el último parche al crear el proyecto; el .com usa 6.0.11) | |
| Base de datos | SQLite (`DJANGO_DB_PATH`) | Volumen o ruta persistente. Suficiente para contactos y casos. |
| Estáticos | WhiteNoise con `CompressedManifestStaticFilesStorage` | Nombres con hash y caché larga. |
| Servidor | Gunicorn (Docker) o Passenger (cPanel, `passenger_wsgi.py`) | D-07. |
| Correo | SMTP del hosting, igual que el .com | Variables `EMAIL_*`. |
| Markdown | No se necesita | El .cl no tiene blog. |
| Dependencias de desarrollo | `ruff`, `pytest`, `pytest-django`, `pytest-playwright`, `axe-playwright-python` y `fonttools` (subconjunto de fuentes) | En `requirements-dev.txt`. |

**No se usa:** Node, Vite, TypeScript, Tailwind, `django-widget-tweaks`, CDN de fuentes, Google Analytics ni Clarity.

## 2. Estructura del repositorio final

```
blandskronSPA/                      # repo github.com/Blandskron/blandskronSPA
├─ AGENTS.md                        # nuevo, para el proyecto .cl (BSK-025)
├─ README.md                        # nuevo
├─ roadmap/                         # este roadmap (se conserva)
├─ .agents/skills/blandskron-cl-cota/SKILL.md   # BSK-017
├─ .github/workflows/quality.yml    # CI Python (BSK-024)
├─ .gitignore  .dockerignore
├─ Dockerfile  docker-compose.yml  docker-entrypoint.sh
└─ web/                             # raíz Django (contiene manage.py)
   ├─ manage.py
   ├─ passenger_wsgi.py
   ├─ requirements.txt  requirements-dev.txt
   ├─ example.env
   ├─ pyproject.toml                # configuración de ruff y pytest
   ├─ config/
   │  ├─ settings.py  urls.py  wsgi.py  asgi.py
   │  ├─ security.py                # SecurityHeadersMiddleware (CSP)
   │  └─ context_processors.py      # sitio: nombre, URL, WhatsApp, correo, año
   ├─ apps/
   │  ├─ core/        # inicio, empresa, legal, errores, robots, sitemap, llms, security.txt, humans.txt, /_cota/
   │  │  ├─ views.py  urls.py  seo.py  sitemaps.py  tests/
   │  ├─ servicios/   # contenido de servicios, preguntas y tecnología propia (sin modelos)
   │  │  ├─ content.py  views.py  urls.py  tests/
   │  ├─ casos/       # modelo Caso, admin, vistas
   │  │  ├─ models.py  admin.py  views.py  urls.py  migrations/  tests/
   │  └─ contacto/    # modelo Lead, formulario, servicio, correos, vistas
   │     ├─ models.py  forms.py  services.py  emails.py  admin.py  views.py  urls.py  migrations/  tests/
   ├─ templates/
   │  ├─ base.html
   │  ├─ partials/    _head.html _header.html _footer.html _tema.html _avisos.html _whatsapp.html
   │  ├─ components/  _separador.html _rotulo_hoja.html _cota.html _cajetin.html _boton.html
   │  │               _fila_indice.html _fase.html _expediente.html _situacion.html _faq.html _campo.html
   │  ├─ core/        inicio.html empresa.html cota.html (guía de estilo)
   │  │  └─ secciones/  _hero.html _situaciones.html _servicios.html _proceso.html _principio.html
   │  │                 _tecnologia.html _casos.html _empresa.html _faq.html _contacto.html
   │  ├─ servicios/   indice.html detalle.html
   │  ├─ casos/       indice.html detalle.html
   │  ├─ contacto/    contacto.html gracias.html _formulario.html
   │  ├─ legal/       privacidad.html terminos.html accesibilidad.html
   │  ├─ errors/      403.html 404.html 500.html 503.html
   │  └─ emails/      acuse.txt acuse.html notificacion.txt
   └─ static/         (ver 03-design-system §10)
```

`INSTALLED_APPS` usa las rutas `apps.core`, `apps.servicios`, `apps.casos` y `apps.contacto`, con `label` cortos (`core`, `servicios`, `casos` y `contacto`).

## 3. Rutas

| Ruta | Vista | Nombre | Indexable |
| --- | --- | --- | --- |
| `/` | `core.inicio` | `core:inicio` | Sí |
| `/servicios/` | `servicios.indice` | `servicios:indice` | Sí |
| `/servicios/<slug>/` | `servicios.detalle` | `servicios:detalle` | Sí |
| `/tecnologia-propia/` | `servicios.tecnologia` | `servicios:tecnologia` | Sí |
| `/casos/` | `casos.indice` (404 si hay menos de 2 casos publicados) | `casos:indice` | Sí, condicional |
| `/casos/<slug>/` | `casos.detalle` | `casos:detalle` | Sí |
| `/empresa/` | `core.empresa` | `core:empresa` | Sí |
| `/contacto/` | `contacto.formulario` (GET y POST) | `contacto:formulario` | Sí |
| `/contacto/gracias/` | `contacto.gracias` | `contacto:gracias` | No (`noindex`) |
| `/privacidad/` | `core.privacidad` | `core:privacidad` | Sí (**se mantiene la URL actual**) |
| `/terminos/` | `core.terminos` | `core:terminos` | Sí (**se mantiene la URL actual**) |
| `/accesibilidad/` | `core.accesibilidad` | `core:accesibilidad` | Sí |
| `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/humans.txt`, `/.well-known/security.txt` | `core.*` | | — |
| `/<DJANGO_ADMIN_PATH>/` | admin | | No |
| `/_cota/` | `core.cota` (solo con `DEBUG`) | `core:cota` | No |

Slugs de servicios (definitivos): `software-a-medida`, `inteligencia-artificial`, `automatizacion-de-procesos`, `ciberseguridad`, `consultoria-y-formacion`.

**Redirecciones** (BSK-061): `/index.html` → `/` (301) y `/privacidad/index.html` → `/privacidad/` (301), lo mismo para términos. `www.blandskron.cl` → `blandskron.cl` (301), mediante `PREPEND_WWW=False` y un middleware o la configuración del servidor. Rutas con barra final (`APPEND_SLASH=True`).

## 4. Modelos

### 4.1 `contacto.Lead`

| Campo | Tipo | Regla |
| --- | --- | --- |
| `nombre` | `CharField(120)` | Obligatorio. |
| `correo` | `EmailField(150)` | Obligatorio. |
| `empresa` | `CharField(160, blank=True)` | Opcional. |
| `telefono` | `CharField(20, blank=True)` | Opcional. Valida el formato chileno o internacional `^\+?[0-9 ]{8,20}$`. |
| `necesidad` | `CharField(choices)` | `software`, `ia`, `automatizacion`, `ciberseguridad`, `consultoria`, `no_se`. |
| `etapa` | `CharField(choices, blank=True)` | `idea`, `existente`, `escalar`. |
| `plazo` | `CharField(choices, blank=True)` | `urgente` (<1 mes), `trimestre`, `explorando`. |
| `mensaje` | `TextField(max 4000)` | Obligatorio, con un mínimo de 20 caracteres. |
| `origen` | `CharField(200, blank=True)` | Ruta desde la que se envió (`request.path` o el campo oculto `origen`, validado como ruta interna). |
| `consentimiento_en` | `DateTimeField` | Momento en que se aceptó la política. Obligatorio. |
| `version_politica` | `CharField(20)` | Por ejemplo, `2026-12`. Viene de `settings.POLITICA_PRIVACIDAD_VERSION`. |
| `estado` | `CharField(choices)` | `nuevo` (por defecto), `contactado`, `en_propuesta`, `ganado`, `descartado`. |
| `notas` | `TextField(blank=True)` | Uso interno. |
| `creado_en` / `actualizado_en` | `DateTimeField` | Automáticos. |

- No se guarda la IP en claro. Para limitar envíos se usa un hash con sal (`settings.SECRET_KEY`) en la caché, no en la base de datos.
- Admin: lista con nombre, empresa, necesidad, estado y creado_en; filtros por estado, necesidad y fecha; búsqueda por nombre, correo y empresa; acción «Exportar CSV»; `notas` editable.
- **Retención** (D-09): comando `purgar_leads` que anonimiza los leads `descartado` con más de 24 meses. Se documenta en la política de privacidad.

### 4.2 `casos.Caso`

`titulo`, `slug` (único), `cliente` (texto, puede ser anónimo: «Distribuidora regional»), `rubro`, `anio`, `servicio` (choices con los mismos slugs de servicios), `situacion`, `que_hicimos`, `resultado` (blank), `tecnologias` (CharField separada por comas), `imagen` (opcional, WebP en `static/img/casos/` por nombre, como el patrón `preview_filename` del .com), `autorizado_por_cliente` (bool), `publicado` (bool), `orden`.

- Restricción: `publicado=True` exige `autorizado_por_cliente=True` (`CheckConstraint`).
- El índice y la sección de inicio solo se muestran con 2 o más casos publicados (D-03).

### 4.3 Contenido sin modelo: `servicios/content.py`

`dataclasses(frozen=True)` con el mismo patrón que `landing/portfolio.py` del .com:

```python
@dataclass(frozen=True)
class Servicio:
    slug: str
    numero: str            # "01"
    nombre: str
    resumen: str           # 1 frase para el índice
    entregamos: tuple[str, ...]
    titulo_seo: str
    descripcion_seo: str
    entrada: str           # entradilla de la página
    para_quien: tuple[str, ...]
    situaciones: tuple[str, ...]
    como: tuple[tuple[str, str], ...]   # (fase, texto)
    tecnologias: tuple[str, ...]
    preguntas: tuple[tuple[str, str], ...]

SERVICIOS: tuple[Servicio, ...] = (...)
SERVICIOS_POR_SLUG = {s.slug: s for s in SERVICIOS}
SITUACIONES = (...)        # portada
FASES = (...)              # proceso
PREGUNTAS = (...)          # portada
TECNOLOGIA_PROPIA = (...)  # Agnara y Kron, adaptado de portfolio.py del .com
```

Los textos salen de [05-contenido.md](05-contenido.md). Una prueba verifica que no contengan palabras de la lista negra (BSK-072).

## 5. Configuración (`config/settings.py`)

Se parte del `settings.py` del .com y se quitan blog, editorial, KaTeX, analítica y `widget_tweaks`.

| Variable | Por defecto | Notas |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | — | Obligatoria si `DEBUG=False`. |
| `DJANGO_DEBUG` | `false` | |
| `DJANGO_ALLOWED_HOSTS` | `""` | Producción: `blandskron.cl,www.blandskron.cl`. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `""` | `https://blandskron.cl`. |
| `DJANGO_SECURE_SSL_REDIRECT` | `true` | |
| `DJANGO_ADMIN_PATH` | `panel-bsk` | Nunca `admin`. |
| `DJANGO_DB_PATH` | `db.sqlite3` | |
| `SITE_URL` | `https://blandskron.cl` | Se usa en canónicas, sitemap y JSON-LD. **No usar `www`.** |
| `CONTACT_EMAIL_PUBLIC` | `contacto@blandskron.com` | D-06: cambiar a `.cl` cuando exista el buzón. |
| `CONTACT_NOTIFY_EMAIL` | igual a `DEFAULT_FROM_EMAIL` | |
| `BLANDSKRON_WHATSAPP` | `""` | Formato `+569XXXXXXXX`. Vacío oculta WhatsApp (igual que `config/site.json`). Se valida en el arranque con la misma regex de `scripts/site-layout.mjs`. |
| `POLITICA_PRIVACIDAD_VERSION` | `2026-12` | |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_SSL`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL`, `EMAIL_SUBJECT_PREFIX` (`[BLANDSKRON] `), `EMAIL_TIMEOUT` | igual que el .com | |

Además: `LANGUAGE_CODE="es-cl"`, `TIME_ZONE="America/Santiago"`, `USE_TZ=True`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS=31536000` (sin `preload` hasta que el dueño lo apruebe), `SECURE_REFERRER_POLICY="strict-origin-when-cross-origin"`, `X_FRAME_OPTIONS="DENY"` y caché `LocMemCache` para el límite de envíos.

## 6. Seguridad

- **CSP** (`config/security.py`, adaptado del .com):
  `default-src 'self'; base-uri 'self'; form-action 'self'; object-src 'none'; frame-ancestors 'none'; img-src 'self' data:; font-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; upgrade-insecure-requests`.
  Sin `unsafe-inline`: el JSON-LD (`type="application/ld+json"`) no se ejecuta y no necesita excepción. `theme.js` se sirve como archivo, no en línea.
- Cabeceras extra: `Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()` y `Cross-Origin-Opener-Policy: same-origin`.
- Formulario: CSRF, campo trampa `sitio_web` oculto con CSS (no con `type=hidden`, para que los bots lo llenen), tiempo mínimo de 3 s entre render y envío mediante una marca firmada con `django.core.signing`, y como máximo 5 envíos por hora por IP con hash.
- `links.py` del .com se adapta con `SITE_HOSTS = {"blandskron.cl", "www.blandskron.cl"}`.
- Los secretos solo viven en `.env`, que nunca se commitea. `example.env` lleva las claves sin valores reales.

## 7. Plantillas: contrato de contexto

Lo inyecta un context processor (`config/context_processors.sitio`): `SITIO = {nombre, razon_social, url, correo, whatsapp_url, anio, ciudad}`.

Cada vista pasa `page_title`, `page_description`, `canonical_url` (opcional; por defecto `SITE_URL + request.path`), `robots_directive` (por defecto `index, follow`), `og_image` (opcional) y `structured_data` (opcional, generado con `core/seo.py`).

`base.html` define los bloques `title`, `meta`, `structured_data`, `body_class`, `content` y `scripts`.

## 8. Pruebas

| Tipo | Herramienta | Cubre |
| --- | --- | --- |
| Unitarias e integración | `pytest-django` | Estado 200/404 de cada ruta; `<title>`, canónica y meta descripción; JSON-LD válido (`json.loads`); sitemap con todas las rutas indexables y sin `/contacto/gracias/`; `robots.txt`; validación, campo trampa, límite, PRG y correos del formulario (`locmem`); restricción de `Caso`; contenido sin palabras de la lista negra. |
| E2E y accesibilidad | `pytest-playwright` y `axe-playwright-python` | Inicio, un servicio, contacto (con error y con éxito), privacidad y 404, a 320, 390, 768, 1024 y 1440 px, en tema claro y oscuro. Cero violaciones axe *serious* o *critical*. Menú móvil con teclado. |
| Lint | `ruff check` y `ruff format --check` | Todo `web/`. |
| Seguridad de la configuración | `manage.py check --deploy` | Con variables de producción de ejemplo. |
| Rendimiento | Lighthouse manual (Chrome DevTools) | Móvil: rendimiento ≥ 95, accesibilidad 100, buenas prácticas 100, SEO 100. LCP < 2,0 s y CLS < 0,05. |

## 9. Despliegue (lo ejecuta el dueño)

- **Opción A (por defecto, D-07): cPanel con Python App (Passenger)**, igual que el .com. Se usa `passenger_wsgi.py`, `collectstatic` en el servidor, `.env` fuera del document root y `migrate`.
- **Opción B: Docker** con `docker compose up --build`, volumen para SQLite y Gunicorn detrás del proxy del hosting.
- Primero va a staging en `staging.blandskron.cl`, protegido con autenticación básica del hosting y `robots_directive=noindex` mediante la variable `SITE_NOINDEX=true`.
- El corte a producción incluye respaldar el document root actual (sitio estático y `.htaccess`), apuntar el dominio a la app y verificar las redirecciones (BSK-081).
