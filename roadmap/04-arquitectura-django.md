# 04 · Arquitectura Django de blandskron.cl

## 1. Stack

| Pieza | Versión o elección | Nota |
| --- | --- | --- |
| Python | 3.13 | Igual que el .com. |
| Django | 6.0.11 (`requirements.txt` fijado) | |
| Base de datos | SQLite (`DJANGO_DB_PATH`) | Ruta configurable; suficiente para contactos y casos. |
| Estáticos | WhiteNoise con `CompressedManifestStaticFilesStorage` | Nombres con hash y caché inmutable. |
| Servidor | Gunicorn (Docker) o Passenger (cPanel, `passenger_wsgi.py`) | `D-07`. |
| Correo | SMTP del hosting (`EMAIL_*`) | Con respaldo seguro: el lead se guarda aunque falle el SMTP. |
| Desarrollo y QA | `ruff`, `pytest`, `pytest-django`, `pytest-playwright`, `axe-playwright-python` y `fonttools[woff]` | En `requirements-dev.txt`. |

**No se usa:** Node, Vite, TypeScript, Tailwind, `django-widget-tweaks`, Google Fonts CDN, Google Analytics ni Clarity.

## 2. Estructura del repositorio final

```
blandskronSPA/
├─ AGENTS.md                        # guía para agentes del proyecto .cl (BSK-025)
├─ README.md                        # documentación raíz para Django (BSK-090)
├─ roadmap/                         # este roadmap (se conserva)
├─ .agents/skills/blandskron-cl-v2/SKILL.md  # skill del sistema visual v2 (BSK-017)
├─ .github/workflows/django.yml     # CI Python (BSK-024)
├─ .gitignore  .dockerignore
├─ Dockerfile  docker-compose.yml  docker-entrypoint.sh
└─ web/                             # raíz Django (contiene manage.py)
   ├─ manage.py  passenger_wsgi.py
   ├─ requirements.txt  requirements-dev.txt  example.env  pyproject.toml
   ├─ config/
   │  ├─ settings.py  urls.py  wsgi.py  asgi.py
   │  ├─ security.py                # SecurityHeadersMiddleware (CSP estricta)
   │  ├─ context_processors.py      # SITIO: nombre, razon_social, url, correo, whatsapp, whatsapp_url, anio, ciudad
   │  └─ whatsapp.py                # validación E.164 de BLANDSKRON_WHATSAPP al arrancar (BSK-058)
   ├─ apps/
   │  ├─ core/        # inicio, empresa, legal, errores, robots, sitemap, llms, security.txt, humans.txt, /_cota/
   │  ├─ servicios/   # 8 soluciones, IA agéntica, industrias, modelos TI y plataformas Lab (sin modelos BD)
   │  ├─ casos/       # modelo Caso, admin y vistas condicionales (≥ 2 casos publicados, D-03)
   │  └─ contacto/    # modelo Lead, forms.py, services.py (anti-spam), emails.py, admin y comando purgar_leads
   ├─ templates/
   │  ├─ base.html
   │  ├─ partials/    _head.html _header.html _footer.html _avisos.html _whatsapp.html
   │  ├─ components/  _logo.html _separador.html _eyebrow.html _boton.html _solucion_card.html
   │  │               _plataforma_card.html _caso_card.html _campo.html _resumen_errores.html
   │  ├─ core/        inicio.html empresa.html cota.html
   │  │  └─ secciones/  _hero.html _soluciones.html _ia_agentica.html _industrias.html _modelos.html
   │  │                 _plataformas.html _casos.html _confianza.html _insights.html _talento.html _contacto.html
   │  ├─ servicios/   indice.html detalle.html tecnologia.html
   │  ├─ casos/       indice.html detalle.html
   │  ├─ contacto/    contacto.html gracias.html _formulario.html _lista_contacto.html
   │  ├─ legal/       privacidad.html terminos.html accesibilidad.html
   │  ├─ errors/      403.html 404.html 500.html 503.html
   │  └─ emails/      acuse.txt acuse.html notificacion.txt
   └─ static/         css/  js/  fonts/  icons/  brand/  img/
```

`INSTALLED_APPS` usa `apps.core`, `apps.servicios`, `apps.casos` y `apps.contacto` con `label` cortos (`core`, `servicios`, `casos`, `contacto`).

## 3. Rutas

| Ruta | Vista | Nombre | Indexable |
| --- | --- | --- | --- |
| `/` | `core.inicio` | `core:inicio` | Sí |
| `/servicios/` | `servicios.indice` | `servicios:indice` | Sí |
| `/servicios/<slug>/` | `servicios.detalle` | `servicios:detalle` | Sí |
| `/tecnologia-propia/` | `servicios.tecnologia` | `servicios:tecnologia` | Sí |
| `/casos/` | `casos.indice` (404 si hay < 2 casos publicados) | `casos:indice` | Sí, condicional (`D-03`) |
| `/casos/<slug>/` | `casos.detalle` | `casos:detalle` | Sí |
| `/empresa/` | `core.empresa` | `core:empresa` | Sí |
| `/contacto/` | `contacto.formulario` (GET y POST) | `contacto:formulario` | Sí |
| `/contacto/gracias/` | `contacto.gracias` | `contacto:gracias` | No (`noindex`) |
| `/privacidad/` | `core.privacidad` | `core:privacidad` | Sí (mantiene URL actual) |
| `/terminos/` | `core.terminos` | `core:terminos` | Sí (mantiene URL actual) |
| `/accesibilidad/` | `core.accesibilidad` | `core:accesibilidad` | Sí |
| `/robots.txt`, `/sitemap.xml`, `/llms.txt`, `/humans.txt`, `/.well-known/security.txt` | `core.*` | | — |
| `/<DJANGO_ADMIN_PATH>/` | admin | | No |
| `/_cota/` | `core.cota` (solo con `DEBUG=True`) | `core:cota` | No |

### Slugs definitivos de las 8 soluciones (`D-15`)

1. `ia-generativa-y-agentes` (`01 · IA generativa y agentes`)
2. `rag-y-conocimiento-corporativo` (`02 · RAG y conocimiento corporativo`)
3. `automatizacion-inteligente` (`03 · Automatización inteligente`)
4. `ingenieria-de-software` (`04 · Ingeniería de software`)
5. `datos-y-analitica` (`05 · Datos y analítica`)
6. `ciberseguridad-y-gobierno-de-ia` (`06 · Ciberseguridad y gobierno de IA`)
7. `cloud-y-devops` (`07 · Cloud y DevOps`)
8. `consultoria-y-formacion` (`08 · Consultoría y formación`)

**Redirecciones (BSK-061):** `/index.html` → `/` (301), `/privacidad/index.html` → `/privacidad/` (301), `/terminos/index.html` → `/terminos/` (301) y `www.blandskron.cl` → `blandskron.cl` (301).

## 4. Modelos

### 4.1 `contacto.Lead`

Alineado con los campos de `blandskron-cl-landing-v2.html` más trazabilidad y cumplimiento legal:

| Campo | Tipo | Regla |
| --- | --- | --- |
| `nombre` | `CharField(120)` | Obligatorio («Nombre y apellido»). |
| `correo` | `EmailField(150)` | Obligatorio («Correo corporativo»). |
| `empresa` | `CharField(160, blank=True)` | Opcional («Empresa»). |
| `cargo` | `CharField(120, blank=True)` | Opcional («Cargo», del formulario v2). |
| `telefono` | `CharField(20, blank=True)` | Opcional. Valida `^\+?[0-9 ]{8,20}$`. |
| `necesidad` | `CharField(choices)` | Chips «¿Qué te interesa?»: `agentes_ia` (Agentes de IA), `rag` (RAG), `automatizacion` (Automatización), `software` (Software a medida), `datos` (Datos y analítica), `ciberseguridad` (Ciberseguridad), `servicios_ti` (Servicios TI), `consultoria` (Consultoría), `otro` (Otro / evaluación general). |
| `mensaje` | `TextField(max 4000)` | Obligatorio («Cuéntanos tu desafío»), mínimo 10 caracteres (en página `/contacto/` o sección de portada). |
| `origen` | `CharField(200, blank=True)` | Ruta interna validada desde donde se envió. |
| `consentimiento_en` | `DateTimeField` | Marca temporal de aceptación de la política de privacidad. |
| `version_politica` | `CharField(20)` | Viene de `settings.POLITICA_PRIVACIDAD_VERSION` (`2026-12`). |
| `estado` | `CharField(choices)` | `nuevo` (por defecto), `contactado`, `en_propuesta`, `ganado`, `descartado`. |
| `notas` | `TextField(blank=True)` | Uso interno en admin. |
| `creado_en` / `actualizado_en` | `DateTimeField` | Automáticos. |

- Sin guardar IP en claro: el límite de 5 envíos/hora usa un hash con sal (`settings.SECRET_KEY`) en `LocMemCache`.
- Comando `purgar_leads` (`D-09`): anonimiza leads `descartado` con más de 24 meses.

### 4.2 `casos.Caso`

`titulo`, `slug` (único), `cliente` (puede ser descriptivo: «Empresa de servicios»), `sector` / `rubro`, `anio`, `servicio` (choices de las 8 soluciones), `desafio` / `situacion`, `solucion` / `que_hicimos`, `resultado` (`blank=True`), `tecnologias` (`CharField` separado por comas), `imagen` (opcional), `autorizado_por_cliente` (`BooleanField`), `publicado` (`BooleanField`), `orden`.

- `CheckConstraint`: `publicado=True` exige `autorizado_por_cliente=True`.
- Portada y `/casos/` solo muestran casos cuando hay **2 o más casos publicados** (`D-03`).

### 4.3 Contenido estructurado: `apps/servicios/content.py`

Dataclasses inmutables (`@dataclass(frozen=True)`) con las 8 soluciones (`SERVICIOS`, `SERVICIOS_POR_SLUG`), etapas del diagrama hero (`PIPELINE_PASOS`), métricas hero (`HERO_METRICAS`), pilares y ciclo de vida de IA agéntica (`PILARES_IA`, `CICLO_VIDA_IA`), las 6 industrias con sus 4 casos de uso cada una (`INDUSTRIAS`), los 4 modelos de prestación TI (`MODELOS_SERVICIO`), los 7 proyectos de Blandskron Lab (`PLATAFORMAS_PROPIAS`), certificaciones y tecnologías (`CERTIFICACIONES`, `TECNOLOGIAS_MARQUEE`), `INSIGHTS` y `VALORES_TALENTO`.

## 5. Configuración y seguridad (`config/settings.py`, `config/security.py`)

- Variables de entorno: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DJANGO_CSRF_TRUSTED_ORIGINS`, `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_ADMIN_PATH` (`panel-bsk`, nunca `admin`), `DJANGO_DB_PATH`, `SITE_URL` (`https://blandskron.cl`, sin `www`), `SITE_NOINDEX`, `CONTACT_EMAIL_PUBLIC`, `CONTACT_NOTIFY_EMAIL`, `BLANDSKRON_WHATSAPP` (formato E.164 `+569XXXXXXXX` o vacío), `POLITICA_PRIVACIDAD_VERSION` y variables `EMAIL_*`.
- **CSP estricta (`config/security.py`):**
  `default-src 'self'; base-uri 'self'; form-action 'self'; object-src 'none'; frame-ancestors 'none'; img-src 'self' data:; font-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; upgrade-insecure-requests`.
  Sin `unsafe-inline`: `theme.js`, `site.js` y `form.js` se cargan como archivos externos desde `/static/js/`, y todas las plantillas están libres de `style="..."` y `onclick="..."`.
- Anti-spam en formulario (`apps/contacto/services.py`): CSRF + campo trampa `sitio_web` oculto por CSS (éxito silencioso sin guardar) + marca temporal firmada (entre 3 s y 24 h) + límite de 5 envíos válidos/hora por HMAC-SHA256 de la IP (el 6.º responde 429) + `origen` limitado a rutas internas + campos de una línea sin caracteres de control.
- Flujo PRG: `/contacto/` guarda el `Lead` **antes** de enviar correos y redirige a `/contacto/gracias/`, que solo responde si la sesión registra un envío (si no, redirige al formulario).
- Correos (`apps/contacto/emails.py`): primero la notificación interna (a `CONTACT_NOTIFY_EMAIL`, con enlace `reverse` al admin) y luego el acuse (texto + HTML) al solicitante, cada uno aislado. Un fallo se registra con `logger.exception`; si falla el acuse, el usuario ve el aviso oficial de [05 §4](05-contenido.md#4-formulario-de-contacto-confirmación-y-correos). `EMAIL_BACKEND` es configurable (consola en desarrollo, `locmem` en pruebas).
- WhatsApp: `BLANDSKRON_WHATSAPP` vacío oculta todo enlace `wa.me`; un valor que no sea E.164 detiene el arranque con `ImproperlyConfigured`.
