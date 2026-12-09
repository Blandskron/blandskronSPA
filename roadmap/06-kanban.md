# 06 · Tablero kanban

Rutas relativas a la raíz del repo `blandskronSPA/`. Diseño visual y de contenido regido por [`propuesta-landing-comercial/blandskron-cl-landing-v2.html`](../propuesta-landing-comercial/blandskron-cl-landing-v2.html) (`D-15`).

Tamaños: **S** ≤ 2 h · **M** ≤ 1 día · **L** ≤ 3 días. **[DUEÑO]** = la ejecuta o aprueba Bastián.

## Tablero

| Backlog | Listo para tomar | En curso | En revisión | Hecho |
| --- | --- | --- | --- | --- |
| BSK-081 · BSK-082 | BSK-001 [DUEÑO] · BSK-003 [DUEÑO] · BSK-004 [DUEÑO] · BSK-080 [DUEÑO] | | BSK-030 · BSK-031 · BSK-032 · BSK-033 · BSK-034 · BSK-016 · BSK-017 · BSK-040 · BSK-041 · BSK-042 · BSK-043 · BSK-044 · BSK-045 · BSK-046 · BSK-048 · BSK-049 · BSK-050 · BSK-055 · BSK-056 · BSK-057 · BSK-058 · BSK-060 · BSK-061 · BSK-062 · BSK-063 · BSK-070 · BSK-071 · BSK-072 · BSK-002 · BSK-090 · BSK-091 | BSK-020 · BSK-010 · BSK-011 · BSK-012 · BSK-013 · BSK-014 · BSK-015 · BSK-021 · BSK-022 · BSK-023 · BSK-024 · BSK-025 |

> Para mover una tarjeta, edita esta tabla y agrega una línea al **Registro** al final del archivo.
>
> Las tarjetas en *Hecho* se retiran del detalle para mantener el tablero corto; su historial queda en el Registro y en `git log`.

### Épicas

| Épica | Tarjetas | Objetivo |
| --- | --- | --- |
| E0 Preparación | 001–004 | Resguardo y activos base del dueño. |
| E1 Sistema visual v2 | 010–017 | Fuentes Manrope/Inter/Plex Mono, tokens Manual v1.0, base, sprite SVG, separador, logo, guía `/_cota/` y skill. |
| E2 Base Django | 020–025 | Proyecto en `web/`, seguridad CSP, WhiteNoise, Docker/Passenger, CI y documentación. |
| E3 Plantillas | 030–034 | Base, cabecera/menú/tema, pie, componentes reutilizables y campos de formulario. |
| E4 Páginas | 040–050 | Contenido de las 8 soluciones, portada v2 completa, subpáginas, casos, legales y errores. |
| E5 Contacto | 055–058 | Modelo `Lead`, formulario real con anti-spam, correos SMTP y WhatsApp. |
| E6 Calidad pública | 060–063 | SEO/JSON-LD, redirecciones, accesibilidad WCAG 2.2 AA y rendimiento. |
| E7 QA | 070–072 | Suite de pruebas, E2E + axe y verificación de consistencia visual/editorial. |
| E8 Despliegue | 080–082 | Staging, producción y postlanzamiento. |
| E9 Limpieza | 090–091 | Repo final solo con el proyecto Django comercial. |

---

## E0 · Preparación

### BSK-001 · Resguardar el Django personal (.com) en su propio repositorio [DUEÑO]
- **Tamaño:** S · **Depende de:** — · **Bloquea:** 091.
- **Aceptación:** el repo remoto privado `Blandskron/blandskron-web-2026` existe sin `.env` ni `*.sqlite3`. La carpeta local sigue intacta hasta BSK-091.

### BSK-002 · Congelar la versión vanilla [DUEÑO]
- **Tamaño:** S · **Depende de:** — · **Bloquea:** 090.
- **Aceptación:** respaldo o tag del sitio estático confirmado por el dueño antes de ejecutar BSK-090.

### BSK-003 · Registrar decisiones [DUEÑO]
- **Tamaño:** S · **Depende de:** —
- **Aceptación:** decisiones registradas en [07-decisiones.md](07-decisiones.md) (`D-01`..`D-15`, con valores por defecto activos para las pendientes).

### BSK-004 · Reunir activos de marca [DUEÑO]
- **Tamaño:** S · **Depende de:** —
- **Aceptación:** logotipo SVG en `roadmap/insumos/` o aplicación del plan B de BSK-015 con `public/brand/blandskron-360.webp` y `-720.webp` + `--logo-filter`.

---

## E1 · Sistema visual Blandskron v2 (`D-15`)

### BSK-016 · Página de referencia `/_cota/` completa
- **Tamaño:** M · **Depende de:** 012, 013, 014, 033, 034
- **Pasos:** ampliar `core/cota.html` con muestrario completo de tokens, tipografía, íconos, botones, tarjetas, separador y estados de formulario en claro y oscuro.
- **Aceptación:** `test_cota_404_en_produccion` en verde y todos los componentes visibles sin errores.

### BSK-017 · Skill del sistema de diseño v2
- **Tamaño:** S · **Depende de:** 016
- **Pasos:** crear `.agents/skills/blandskron-cl-v2/SKILL.md` (< 120 líneas) resumiendo `03-design-system.md` (tokens, componentes, CSP sin inline y verificación responsive/temas).
- **Aceptación:** menos de 120 líneas y todos los enlaces Markdown resuelven.

---

## E3 · Plantillas y componentes

### BSK-030 · `base.html`, `<head>` y context processor
- **Tamaño:** M · **Depende de:** 011, 021
- **Pasos:** `config/context_processors.py` (`SITIO`), `templates/base.html` (`lang="es-CL"`, clase `no-js`, enlace `.skip`, `<main id="contenido" tabindex="-1">`) y `partials/_head.html` (`theme.js` externo síncrono, precarga de Manrope e Inter, hojas CSS, metadatos SEO/OG y bloque `structured_data`).
- **Aceptación:** HTML válido, canónica sin `www` y `SITE_NOINDEX=true` fuerza `noindex`.

### BSK-031 · Barra utilitaria, cabecera, menú móvil y selector de tema
- **Tamaño:** M · **Depende de:** 030, 013, 015
- **Pasos:** `partials/_header.html` (`.util` + `.header` del diseño v2), `static/js/theme.js` (`bsk-cl-theme`, sincroniza `data-theme` y `meta#theme-color` sin parpadeo) y `static/js/site.js` (estado `.scrolled` de cabecera, menú móvil con `aria-expanded` y `Escape`, frase rotativa, `.reveal` con `IntersectionObserver` y tabs WAI-ARIA de industrias).
- **Aceptación:** navegable con teclado y sin JS; Escape cierra el menú móvil y devuelve el foco; el tema persiste sin parpadeo.

### BSK-032 · Pie de página
- **Tamaño:** S · **Depende de:** 030 · **Leer:** [05 §5](05-contenido.md)
- **Pasos:** `partials/_footer.html` con las 5 columnas del diseño v2, año dinámico y enlaces legales/externos.
- **Aceptación:** responsive (5 columnas en escritorio, 2 en tableta/móvil), enlaces externos seguros.

### BSK-033 · Componentes del diseño v2
- **Tamaño:** L · **Depende de:** 012, 013, 014
- **Pasos:** crear en `templates/components/` (`_eyebrow.html`, `_boton.html`, `_solucion_card.html`, `_plataforma_card.html`, `_caso_card.html`) y `partials/_avisos.html`, más todos los estilos de componentes en `web/static/css/components.css` fieles a `blandskron-cl-landing-v2.html`.
- **Aceptación:** todos los componentes renderizan en `/_cota/` en claro y oscuro sin estilos en línea ni colores fuera de `tokens.css`.

### BSK-034 · Campos de formulario y chips
- **Tamaño:** M · **Depende de:** 033
- **Pasos:** `components/_campo.html` para `BoundField` con `.field`, `.err`, `aria-invalid`, `aria-describedby`, chips accesibles `.chips`/`.chip` para `RadioSelect`, casilla `.consent` y resumen de errores.
- **Aceptación:** estados normal, foco, seleccionado y error visibles en `/_cota/` sin violaciones de accesibilidad.

---

## E4 · Páginas y contenido

### BSK-040 · Módulo de contenido (`apps/servicios/content.py`)
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [04 §4.3](04-arquitectura-django.md), [05](05-contenido.md)
- **Pasos:** dataclasses inmutables con las **8 soluciones**, pasos del pipeline hero, métricas, IA agéntica (pilares y ciclo de vida), las 6 industrias con sus casos de uso, los 4 modelos de prestación TI, las 7 plataformas de Blandskron Lab, certificaciones, tecnologías, insights y talento.
- **Aceptación:** pruebas verifican 8 soluciones con los slugs definitivos de 04 §3 y cero marcadores `[...]` o `PENDIENTE`.

### BSK-041 · Portada: Hero, diagrama Agente + RAG y métricas
- **Tamaño:** M · **Depende de:** 033, 040
- **Pasos:** `core/secciones/_hero.html` y vista `core.inicio` sirviendo `/`. Incluye titular `.h-xl`, rotador, CTA, diagrama `.pipeline` de 5 etapas y barra `.proof` de 4 hitos.
- **Aceptación:** sin desborde a 320 px; rotador pausado con `prefers-reduced-motion`.

### BSK-042 · Portada: Soluciones (8 líneas) e IA agéntica
- **Tamaño:** M · **Depende de:** 041
- **Pasos:** `core/secciones/_soluciones.html` (grilla 4×2 enlazada a `/servicios/<slug>/`) y `core/secciones/_ia_agentica.html` (3 pilares + ciclo de vida de 5 etapas).
- **Aceptación:** 8 soluciones con enlace válido y etiqueta destacada `.pillar.feature` accesible en ambos temas.

### BSK-043 · Portada: Industrias (tabs SSR + ARIA) y Modelos de servicio TI
- **Tamaño:** M · **Depende de:** 041
- **Pasos:** `core/secciones/_industrias.html` (renderizado en servidor para las 6 industrias con mejora interactiva de pestañas en `site.js`) y `core/secciones/_modelos.html` (4 modelos TI).
- **Aceptación:** pestañas operables con flechas de teclado, `Home`/`End` y legibles sin JS.

### BSK-044 · Portada: Plataformas Lab, Confianza, Insights y Talento
- **Tamaño:** M · **Depende de:** 041
- **Pasos:** `_plataformas.html` (5 plataformas en portada + enlace a `/tecnologia-propia/`), `_confianza.html` (certificaciones + marquee de tecnologías), `_insights.html` y `_talento.html` (con banda Principio Blandskron y separadores B).
- **Aceptación:** enlaces externos con `rel="noopener"`, marquee sin animación bajo `prefers-reduced-motion: reduce`.

### BSK-045 · Páginas de soluciones (`/servicios/` y `/servicios/<slug>/`) y `/tecnologia-propia/`
- **Tamaño:** L · **Depende de:** 040, 033
- **Pasos:** vistas y plantillas de índice de soluciones, detalle de cada una de las 8 soluciones (con migas de pan, entregables, etapas, FAQ, enlaces a otras soluciones y CTA `?necesidad=<clave>`) y catálogo completo de 7 plataformas en `/tecnologia-propia/`.
- **Aceptación:** 8 rutas de solución responden 200 con `<title>` y meta description únicos (404 en slug inexistente); `/tecnologia-propia/` lista los 7 proyectos Lab.

### BSK-046 · Página `/empresa/` y unión completa de portada con contacto
- **Tamaño:** M · **Depende de:** 041..044, 056
- **Pasos:** vista y plantilla `core/empresa.html` (`/empresa/`), e integración de `contacto/_formulario.html` (`action="/contacto/"`, `origen=/`) en la sección `#contacto` de la portada.
- **Aceptación:** portada completa fiel a `blandskron-cl-landing-v2.html` conectada al formulario Django real.

### BSK-048 · Casos (`apps/casos`)
- **Tamaño:** M · **Depende de:** 033 · **Leer:** [04 §4.2](04-arquitectura-django.md)
- **Pasos:** modelo `Caso` con `CheckConstraint(publicado ⇒ autorizado_por_cliente)`, migración, admin, vistas `/casos/` y `/casos/<slug>/`, y sección `_casos.html` en portada condicional a ≥ 2 casos publicados (`D-03`).
- **Aceptación:** pruebas de restricción de integridad, ocultamiento en portada con < 2 casos y 404 en `/casos/` con < 2 casos.

### BSK-049 · Páginas legales (`/privacidad/`, `/terminos/`, `/accesibilidad/`)
- **Tamaño:** M · **Depende de:** 030
- **Pasos:** migrar textos legales aprobados a `templates/legal/*.html`, actualizar Privacidad con el tratamiento del formulario `Lead` y retención de 24 meses (`D-09`), y crear Accesibilidad WCAG 2.2 AA.
- **Aceptación:** las 3 rutas responden 200 con metadatos y fechas actualizadas.

### BSK-050 · Páginas de error (`403`, `404`, `500`, `503`)
- **Tamaño:** S · **Depende de:** 030
- **Pasos:** manejadores `handler403`, `handler404`, `handler500` (plantilla autónoma sin consultas a BD) y plantilla `503.html`.
- **Aceptación:** pruebas de 404 y 500 con `DEBUG=False`.

---

## E5 · Contacto

### BSK-055 · Modelo `Lead`, admin y comando `purgar_leads`
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [04 §4.1](04-arquitectura-django.md)
- **Pasos:** modelo `Lead` (con `cargo` y opciones `necesidad` del v2), migración, admin con filtros, búsqueda y exportación CSV UTF-8 con BOM, y comando `purgar_leads` (`D-09`).
- **Aceptación:** pruebas de modelo, exportación CSV en admin y anonimización de leads > 24 meses.

### BSK-056 · Formulario `ContactoForm`, vistas PRG, anti-spam y `form.js`
- **Tamaño:** L · **Depende de:** 055, 034
- **Pasos:** `ContactoForm` con campo trampa `sitio_web` y marca temporal firmada (≥ 3 s), vistas `/contacto/` y `/contacto/gracias/` (PRG con sesión), preselección `?necesidad=`, límite 5/hora por hash de IP, validación de `origen` interno y `static/js/form.js`.
- **Aceptación:** pruebas de envío válido, inválido, honeypot, envío < 3 s, rate limit (6.º envío) y CSRF.

### BSK-057 · Correos de confirmación y notificación
- **Tamaño:** M · **Depende de:** 056
- **Pasos:** `apps/contacto/emails.py` con acuse al solicitante (texto + HTML limpio) y notificación interna con enlace al admin; tolerancia a fallos SMTP registrando `logger.exception` y mostrando aviso al usuario sin perder el `Lead`.
- **Aceptación:** pruebas con `locmem` y con fallo SMTP simulado.

### BSK-058 · WhatsApp configurable y enlaces de contacto
- **Tamaño:** S · **Depende de:** 030
- **Pasos:** validación E.164 de `BLANDSKRON_WHATSAPP`, generación de `whatsapp_url` en `context_processors.py` y parcial `partials/_whatsapp.html` (oculto si la variable está vacía).
- **Aceptación:** sin enlaces `wa.me` cuando `BLANDSKRON_WHATSAPP` está vacío; fallo temprano claro si el formato es inválido.

---

## E6 · Calidad pública

### BSK-060 · SEO, JSON-LD, sitemap y archivos técnicos
- **Tamaño:** M · **Depende de:** 045, 046, 048, 049, 050
- **Pasos:** `core/seo.py` (`Organization`, `WebSite`, `Service` para las 8 soluciones, `FAQPage`, `BreadcrumbList`), `sitemap.xml` (sin `/contacto/gracias/` ni `/_cota/`), `robots.txt`, `llms.txt`, `humans.txt`, `/.well-known/security.txt` e imagen OG `static/brand/social.png` (1200×630).
- **Aceptación:** JSON-LD válido (`json.loads`) y sitemap con las 8 soluciones.

### BSK-061 · Redirecciones y compatibilidad
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** redirecciones 301 de `/index.html`, `/privacidad/index.html`, `/terminos/index.html` y middleware de redirección `www.blandskron.cl` → `blandskron.cl`.
- **Aceptación:** pruebas de estado 301 y destino exacto en los 4 casos.

### BSK-062 · Auditoría de accesibilidad WCAG 2.2 AA
- **Tamaño:** M · **Depende de:** 046, 045, 049, 056
- **Pasos:** revisión de teclado, foco, contraste en ambos temas, reflow a 320 px, tabs ARIA y formularios; documentación en `web/docs/accesibilidad.md`.
- **Aceptación:** cero hallazgos abiertos de nivel A o AA.

### BSK-063 · Presupuesto de rendimiento
- **Tamaño:** S · **Depende de:** 046
- **Aceptación:** verificación de peso de activos CSS/JS/fuentes sin comprimir, cabeceras de caché, precargas y ausencia de bloqueo de renderizado.

---

## E7 · QA

### BSK-070 · Suite completa de pruebas Django
- **Tamaño:** M · **Depende de:** 045, 046, 056, 060, 061
- **Aceptación:** cobertura alta de `apps/` y todas las rutas públicas de 04 §3 con pruebas de estado, metadatos y seguridad.

### BSK-071 · Pruebas E2E con Playwright y axe-core
- **Tamaño:** M · **Depende de:** 070
- **Pasos:** `web/tests/e2e/` probando portada, detalle de solución, tabs de industrias, menú móvil, cambio de tema, formulario de contacto, privacidad y 404 en 5 anchos × 2 temas con `axe-playwright-python`.
- **Aceptación:** 0 violaciones axe *serious* o *critical*.

### BSK-072 · Verificación editorial, CSP y consistencia v2
- **Tamaño:** S · **Depende de:** 046, 045
- **Pasos:** pruebas automáticas que verifican cero estilos `style=` o manejadores `on*=` en plantillas, cero colores hexadecimales fuera de `tokens.css`, cero referencias a Google Fonts CDN y cero marcadores `[...]` o `PENDIENTE` en plantillas y `content.py`.
- **Aceptación:** todas las pruebas de consistencia en verde.

---

## E8 · Despliegue y E9 · Limpieza

### BSK-080 · Staging [DUEÑO] · **M** · Depende de 070, 071, 049
### BSK-081 · Producción y corte [DUEÑO] · **M** · Depende de 080
### BSK-082 · Postlanzamiento [DUEÑO] · **S** · Depende de 081

### BSK-090 · Eliminar el sitio vanilla y borradores antiguos
- **Tamaño:** S · **Depende de:** 002, 081 (o confirmación explícita de Bastián al cerrar el desarrollo)
- **Pasos:** eliminar archivos del sitio Vite/Node (`src/`, `public/`, `scripts/`, `tests/`, `config/`, `deploy/`, `index.html`, `404.html`, `privacidad/`, `terminos/`, `package*.json`, configs JS/TS y `.github/workflows/quality.yml`), conservar `roadmap/` y dejar `README.md` raíz definitivo para Django.

### BSK-091 · Eliminar `blandskron-web-2026/` del árbol local
- **Tamaño:** S · **Depende de:** 001 (verificado por el dueño), 090
- **Pasos:** previa confirmación explícita de Bastián de que `.env`, la base SQLite y el código de `blandskron-web-2026/` están respaldados fuera de este repositorio, eliminar la carpeta local no versionada.

---

## Registro

| Fecha | Tarjeta | De → a | Quién | Nota |
| --- | --- | --- | --- | --- |
| 2026-12-08 | BSK-020 | → Hecho | Gemini · Bastián | Proyecto Django 6.0 en `web/` con 4 apps, `settings.py`, `requirements*.txt`, `example.env` y `pyproject.toml`. |
| 2026-12-08 | BSK-010 | → Hecho | Gemini · Bastián | Fuentes WOFF2 autohospedadas (Manrope, Inter, Plex Mono) y licencias OFL. |
| 2026-12-08 | BSK-011 | → Hecho | Gemini · Bastián | `tokens.css` del Manual v1.0 y pruebas de contraste. |
| 2026-12-08 | BSK-012 | → Hecho | Gemini · Bastián | `base.css` y página `/_cota/`. Se aprueba `D-15` (diseño v2 en todo el sitio). |
| 2026-12-08 | BSK-013 | En curso → En revisión | Gemini | `sprite.svg` (23 símbolos), `whatsapp-glyph.svg` y alineación de fuentes, tokens y base a la v2. |
| 2026-12-08 | — | — | Claude | Limpieza: se retiran tarjetas hechas, la maqueta Cota (`muestra-cota/`) y `PROMPT-AGENTE.md`, obsoletos tras `D-15`. |
| 2026-12-08 | BSK-013 | En revisión → Hecho | Bastián | Aprobada; retirada del detalle del tablero. |
| 2026-12-08 | BSK-014 | Listo para tomar → En curso | Gemini | Inicia componente `_separador.html` y estilos `.sep` en `components.css`. |
| 2026-12-08 | BSK-014 | En curso → En revisión | Gemini | Crea `templates/components/_separador.html` (símbolo B 17×31 exacto, `aria-hidden="true"`), `static/css/components.css` (`.sep`, `.sep-line`, `.sep-mark`), vista previa en `/_cota/` y pruebas en `test_separador.py`. |
| 2026-12-09 | BSK-014 | En revisión → Hecho | Bastián | Aprobada; retirada del detalle del tablero. |
| 2026-12-09 | BSK-015 | Listo para tomar → En curso | Gemini | Inicia copia de logotipo WebP responsive y generación de `favicon.svg` y `apple-touch-icon.png` (180×180). |
| 2026-12-09 | BSK-015 | En curso → En revisión | Gemini | Agrega `blandskron-360.webp`, `blandskron-720.webp`, `favicon.svg`, `favicon.png` (48×48), `apple-touch-icon.png` (180×180) y `logo-square.png`, componente `components/_logo.html`, estilos `.brand` y pruebas en `test_brand.py` (21 pruebas OK). |
| 2026-12-09 | BSK-015 | En revisión → Hecho | Bastián | Aprobada; retirada del detalle del tablero. |
| 2026-12-09 | BSK-021 | Listo para tomar → En curso | Gemini | Inicia `config/security.py` (CSP estricta y cabeceras), `apps/core/links.py` y filtro `es_externo`. |
| 2026-12-09 | BSK-021 | En curso → En revisión | Gemini | Implementa `SecurityHeadersMiddleware` (CSP estricta sin `unsafe-inline`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`), `apps/core/links.py`, filtro `es_externo`, ajustes HSTS/cookies/SameSite y 26 pruebas en verde. |
| 2026-12-09 | BSK-021 | En revisión → Hecho | Bastián | Aprobada al autorizar avance por lotes/épicas; desbloquea `BSK-030`. |
| 2026-12-09 | BSK-022 | Listo para tomar → En revisión | Gemini | Configura `WhiteNoiseMiddleware`, `CompressedManifestStaticFilesStorage`, `WHITENOISE_MAX_AGE=31536000` y `test_staticfiles.py`. |
| 2026-12-09 | BSK-023 | Listo para tomar → En revisión | Gemini | Crea `Dockerfile`, `docker-compose.yml` (`blandskron/blandskron-cl`), `docker-entrypoint.sh` (LF vía `.gitattributes`), `.dockerignore`, `web/passenger_wsgi.py` y pruebas en `test_deploy_files.py`. |
| 2026-12-09 | BSK-024 | Listo para tomar → En revisión | Gemini | Crea `.github/workflows/django.yml` (Python 3.13: Ruff, `check --deploy`, `makemigrations --check`, `collectstatic`, `pytest` y job E2E con Playwright Chromium). |
| 2026-12-09 | BSK-025 | Listo para tomar → En revisión | Gemini | Crea `AGENTS.md` raíz y `web/README.md` y verifica resolución de todos los enlaces Markdown en `test_docs_links.py` (31 pruebas OK). |
| 2026-12-09 | BSK-022..025 | En revisión → Hecho | Bastián | Aprobado lote E2; retiradas del detalle del tablero. |
| 2026-12-09 | BSK-030..032 | Listo para tomar → En revisión | Gemini | Crea `context_processors.py` (`SITIO`), `base.html`, `partials/_head.html`, `_header.html`, `_footer.html`, `theme.js`, `site.js` y `pages.css`. |
| 2026-12-09 | BSK-033..034 | Listo para tomar → En revisión | Gemini | Completa `components.css` (diseño v2 sin hex fuera de `tokens.css`), parciales reutilizables (`_eyebrow`, `_boton`, `_solucion_card`, `_plataforma_card`, `_caso_card`, `_avisos`), `core_forms.py`, `_campo.html` (estándar, chips y consentimiento) y `_resumen_errores.html`. |
| 2026-12-09 | BSK-016..017 | Backlog → En revisión | Gemini | Completa guía `/_cota/` sobre `base.html` (verificada en navegador a 320, 390 y 1440 px en claro/oscuro sin desborde) y crea `.agents/skills/blandskron-cl-v2/SKILL.md` (< 120 líneas, 35 pruebas OK). |
| 2026-12-09 | BSK-055 | Listo para tomar → En revisión | Claude | Modelo `Lead`, migración `0001`, admin con filtros y CSV UTF-8 con BOM (celdas sanitizadas contra inyección de fórmulas) y comando `purgar_leads`; pruebas en `apps/contacto/tests/test_lead.py`. |
| 2026-12-09 | BSK-056 | Backlog → En revisión | Claude | `ContactoForm` (8 chips, trampa `sitio_web`, marca firmada ≥ 3 s y ≤ 24 h, campos de una línea sin caracteres de control), vistas PRG `/contacto/` y `/contacto/gracias/` (redirige si no hubo envío), `?necesidad=` por clave o slug, 5 envíos/hora por HMAC de IP (429 al 6.º), `origen` interno y `form.js` (doble envío, foco en resumen, bfcache). |
| 2026-12-09 | BSK-057 | Backlog → En revisión | Claude | `emails.py`: notificación interna primero y acuse después, cada uno aislado; un fallo se registra con `logger.exception`, conserva el `Lead` y muestra el aviso oficial. Plantillas `emails/acuse.{txt,html}` y `notificacion.txt` con enlace `reverse` al admin. |
| 2026-12-09 | BSK-058 | Listo para tomar → En revisión | Claude | `config/whatsapp.py` (E.164, falla al arrancar), `whatsapp_url` en `SITIO`, `partials/_whatsapp.html` flotante (`.wa-flotante`, oculto si la variable está vacía) y lista lateral de contacto. 68 pruebas OK (`manage.py test` y `pytest`); revisión visual en 390 px claro y 1440 px oscuro. |
| 2026-12-09 | BSK-002 | Listo para tomar → En revisión | Claude | Tag anotado `vanilla-final` creado y publicado en `origin` como respaldo del sitio estático, con aprobación de Bastián. |
| 2026-12-09 | BSK-090 | Backlog → En revisión | Claude | Por instrucción de Bastián (antes de 081): retirados `src/`, `public/`, `scripts/`, `tests/`, `config/`, `deploy/`, `docs/`, `index.html`, `404.html`, `privacidad/`, `terminos/`, `package*.json`, configs JS/TS, `.htmlvalidate.json`, `.prettierignore` y `quality.yml`; `README.md`, `.gitignore` y `.dockerignore` reescritos para Django. Producción sigue sirviendo el vanilla hasta BSK-081. |
| 2026-12-09 | BSK-091 | Backlog → En revisión | Claude | Carpeta local `blandskron-web-2026/` eliminada con confirmación de Bastián; también `release/`, `dist/`, `node_modules/` y cachés locales. |
| 2026-12-09 | Docs | — | Claude | Revisión de todos los `.md`: estado real en `AGENTS.md` y `web/README.md`, `01-analisis.md` marcado como histórico, flujo de contacto y WhatsApp en `03`/`04`, skill con contacto y WhatsApp, tráiler por agente en `D-15`. |
| 2026-12-09 | BSK-040..046, 048..050 | Listo para tomar / Backlog → En revisión | Gemini | Completa Épica E4: `apps/servicios/content.py` (8 soluciones, 6 industrias, 4 modelos, 7 plataformas verificadas incluyendo KronLearn y KronPlan desde `blandskron.com`), `apps/casos` (`Caso` con `CheckConstraint`, migración `0001`, vistas condicionales `D-03`), portada `/` completa con secciones y formulario real, `/empresa/`, `/servicios/`, `/servicios/<slug>/`, `/tecnologia-propia/`, legales (`/privacidad/`, `/terminos/`, `/accesibilidad/`), errores (`403/404/500/503`) y 88 pruebas en verde. |
| 2026-12-09 | BSK-060..063 | Listo para tomar → En revisión | Gemini | Completa Épica E6: `apps/core/seo.py` y tag `json_ld` (`Organization`, `WebSite`, `Service`×8, `FAQPage`, `BreadcrumbList`), `sitemap.xml`, `robots.txt`, `llms.txt`, `humans.txt`, `/.well-known/security.txt`, imagen OG `brand/social.png` (1200×630), redirecciones 301 (`/index.html`, `/privacidad/index.html`, `/terminos/index.html` y `CanonicalHostMiddleware` `www`→canónico), auditoría WCAG 2.2 AA en `web/docs/accesibilidad.md` y pruebas de presupuesto de rendimiento. |
| 2026-12-09 | BSK-070..072 | Listo para tomar / Backlog → En revisión | Gemini | Completa Épica E7 (QA): `test_qa_rutas_y_consistencia.py` (todas las rutas públicas de `04 §3`, cabeceras CSP/seguridad, metadatos, JSON-LD, cero `style=`/`on*=`, cero `#hex` fuera de `tokens.css`, cero Google Fonts CDN y cero marcadores `[...]`/`PENDIENTE`) y suite E2E `web/tests/e2e/` con Playwright Chromium + `axe-playwright-python` (5 anchos × 2 temas, tabs ARIA, menú móvil, tema persistente, contacto E2E y 404). 106 pruebas Django + 20 pruebas E2E en verde (0 violaciones axe graves). Solo restan tarjetas `[DUEÑO]` de despliegue (`BSK-080..082`). |
