# 06 · Tablero kanban

Rutas relativas a la raíz del repo `blandskronSPA/`. Diseño visual y de contenido regido por [`propuesta-landing-comercial/blandskron-cl-landing-v2.html`](../propuesta-landing-comercial/blandskron-cl-landing-v2.html) (`D-15`).

Tamaños: **S** ≤ 2 h · **M** ≤ 1 día · **L** ≤ 3 días. **[DUEÑO]** = la ejecuta o aprueba Bastián.

## Tablero

| Backlog | Listo para tomar | En curso | En revisión | Hecho |
| --- | --- | --- | --- | --- |
| BSK-016 · BSK-017 · BSK-030 … BSK-034 · BSK-041 … BSK-050 · BSK-056 … BSK-060 · BSK-062 … BSK-091 | BSK-001 [DUEÑO] · BSK-002 [DUEÑO] · BSK-003 [DUEÑO] · BSK-004 [DUEÑO] · BSK-014 · BSK-015 · BSK-021 · BSK-022 · BSK-023 · BSK-024 · BSK-025 · BSK-040 · BSK-055 · BSK-061 | | BSK-013 | BSK-020 · BSK-010 · BSK-011 · BSK-012 |

> Para mover una tarjeta, edita esta tabla y agrega una línea al **Registro** al final del archivo.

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

### BSK-010 · Fuentes autohospedadas
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [03 §3](03-design-system.md#3-tipografía)
- **Pasos:** subconjunto latino WOFF2 de **Manrope** (`manrope-var.woff2`), **Inter** (`inter-var.woff2`) e **IBM Plex Mono** (`plex-mono-400.woff2`, `plex-mono-500.woff2`), licencias OFL en `web/static/fonts/licencias/` y comandos documentados en `web/static/fonts/README.md`.
- **Aceptación:** peso total ≤ 220 KB; soporte completo de caracteres en español; cero peticiones a Google Fonts CDN.

### BSK-011 · tokens.css
- **Tamaño:** M · **Depende de:** 010 · **Leer:** [03 §2–§4](03-design-system.md)
- **Pasos:** `web/static/css/tokens.css` en `@layer tokens` con primitivos del Manual de marca v1.0 (`#4A148C`, `#2E0B59`, `#6D28D9`, `#7C3AED`, `#A78BFA`, `#C4B5FD`), semánticos claro/oscuro + `prefers-color-scheme`, `@font-face` con fallbacks métricos, escala tipográfica, radios y movimiento.
- **Aceptación:** ningún color hexadecimal `#...` fuera de `tokens.css` en `web/static/css/`; contrastes de texto verificados por prueba automática (WCAG AA).

### BSK-012 · base.css
- **Tamaño:** M · **Depende de:** 011
- **Pasos:** reset moderno, tipografía base (`body` en Inter, `h1`–`h4` en Manrope, `.eyebrow` en Plex Mono, `.h-xl`, `.h-l`, `.lead`), contenedor `.wrap`/`.contenedor`, secciones `.sec`, `:focus-visible`, `.sr-only`, `.skip`, `.reveal` (visible en `.no-js`) y `prefers-reduced-motion: reduce`; página inicial `/_cota/`.
- **Aceptación:** `/_cota/` responde 200 en `DEBUG=True` (404 en `DEBUG=False`) y renderiza sin desborde horizontal a 320, 768 y 1440 px en ambos temas.

### BSK-013 · Sprite de íconos
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [03 §6](03-design-system.md#6-iconografía-webstaticiconsspritesvg)
- **Pasos:** crear `web/static/icons/sprite.svg` con todos los `<symbol>` del diseño v2 (`flecha-der`, `ok`, `simbolo-b`, `documento`, `capas`, `buscar`, `agente`, `rayo`, `equipo`, `engranaje`, `caja`, `brujula`, `sol`, `luna`) y los de interfaz (`flecha-abajo`, `externo`, `correo`, `menu`, `cerrar`, `mas`, `alerta`, `monitor`, `descargar`), usando `currentColor` sin colores fijos y `< 1 KB` por símbolo. Copiar `public/brand/whatsapp-glyph.svg` a `web/static/brand/whatsapp-glyph.svg`.
- **Aceptación:** todos los íconos aparecen en `/_cota/`; no hay colores hexadecimales fijos en `sprite.svg`; cada `<symbol>` pesa `< 1 KB`.

### BSK-014 · Separador B
- **Tamaño:** S · **Depende de:** 011 · **Leer:** [03 §5.1](03-design-system.md) y `blandskron-cl-landing-v2.html`
- **Pasos:** crear `web/templates/components/_separador.html` con el trazado exacto `17×31` del símbolo B y sus reglas `.sep`, `.sep-line`, `.sep-mark` en `web/static/css/components.css`.
- **Aceptación:** proporción `17×31` exacta, `aria-hidden="true"`, usa tokens `--sep-line` y `--accent-text` en ambos temas.

### BSK-015 · Logotipo y favicons
- **Tamaño:** S · **Depende de:** 020 (usa plan B mientras BSK-004 no entregue SVG nuevo)
- **Pasos:** copiar `public/brand/blandskron-360.webp` y `blandskron-720.webp` a `web/static/brand/`, configurar `.logo` con `filter: var(--logo-filter)` para legibilidad perfecta en claro y oscuro (igual que `blandskron-cl-landing-v2.html`), generar `web/static/brand/favicon.svg` desde el símbolo B oficial y `apple-touch-icon.png` de 180×180 px (más `favicon.png`).
- **Aceptación:** logotipo nítido en ambos temas y favicons listos y verificados.

### BSK-016 · Página de referencia `/_cota/` completa
- **Tamaño:** M · **Depende de:** 012, 013, 014, 033, 034
- **Pasos:** ampliar `core/cota.html` con muestrario completo de tokens, tipografía, íconos, botones, tarjetas, separador y estados de formulario en claro y oscuro.
- **Aceptación:** `test_cota_404_en_produccion` en verde y todos los componentes visibles sin errores.

### BSK-017 · Skill del sistema de diseño v2
- **Tamaño:** S · **Depende de:** 016
- **Pasos:** crear `.agents/skills/blandskron-cl-v2/SKILL.md` (< 120 líneas) resumiendo `03-design-system.md` (tokens, componentes, CSP sin inline y verificación responsive/temas).
- **Aceptación:** menos de 120 líneas y todos los enlaces Markdown resuelven.

---

## E2 · Base Django

### BSK-020 · Andamiaje del proyecto en `web/`
- **Tamaño:** M · **Depende de:** — · **Estado:** Hecho.

### BSK-021 · Seguridad y CSP
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [04 §5](04-arquitectura-django.md), `.com/blandskron/security.py` y `links.py`
- **Pasos:** `config/security.py` con CSP estricta y cabeceras `Permissions-Policy` y `Cross-Origin-Opener-Policy`; `apps/core/links.py` y filtro `es_externo` para hosts de `blandskron.cl`.
- **Aceptación:** `check --deploy` sin errores (solo `W021` documentado) y prueba exacta de cabecera CSP.

### BSK-022 · Estáticos con WhiteNoise
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** `WhiteNoiseMiddleware` tras `SecurityMiddleware`, `CompressedManifestStaticFilesStorage` (con `StaticFilesStorage` en tests) y `WHITENOISE_MAX_AGE = 31536000`.
- **Aceptación:** `collectstatic` genera archivos con hash y sirve `Cache-Control: max-age=31536000, immutable`.

### BSK-023 · Docker y Passenger
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** `Dockerfile`, `docker-compose.yml`, `docker-entrypoint.sh`, `.dockerignore` y `web/passenger_wsgi.py` adaptados a `web/` y `config.wsgi`.
- **Aceptación:** `passenger_wsgi` importa sin errores y configuración Docker lista para `127.0.0.1:8000`.

### BSK-024 · CI en GitHub Actions
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** `.github/workflows/django.yml` (Python 3.13): `ruff check`, `ruff format --check`, `check --deploy`, `makemigrations --check --dry-run`, `pytest` y job E2E.
- **Aceptación:** workflow válido y en verde en `main`.

### BSK-025 · AGENTS.md y documentación del proyecto
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** `web/README.md` y `AGENTS.md` en la raíz con comandos reales (incluida nota de `python.exe -m` en Windows 11), arquitectura y definición de hecho.
- **Aceptación:** todos los enlaces Markdown resuelven.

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
| 2026-12-08 | — | — | Claude | Roadmap inicial creado. |
| 2026-12-08 | BSK-020 | Listo para tomar → En curso | Gemini | Inicia andamiaje del proyecto Django en `web/`. |
| 2026-12-08 | BSK-020 | En curso → En revisión | Gemini | Crea proyecto Django 6.0.11 en `web/` con 4 apps, `settings.py`, `requirements*.txt`, `example.env`, `pyproject.toml` y `.gitignore`. |
| 2026-12-08 | BSK-020 | En revisión → Hecho | Bastián | Aprobada; flujo directo en `main`. |
| 2026-12-08 | BSK-010 | Backlog → En revisión | Gemini | Fuentes WOFF2 autohospedadas iniciales y licencias OFL. |
| 2026-12-08 | BSK-010 | En revisión → Hecho | Bastián | Aprobada. |
| 2026-12-08 | BSK-011 | Backlog → En revisión | Gemini | `tokens.css` inicial y pruebas de contraste. |
| 2026-12-08 | BSK-011 | En revisión → Hecho | Bastián | Aprobada. |
| 2026-12-08 | BSK-012 | Backlog → En revisión | Gemini | `base.css` inicial y página `/_cota/`. |
| 2026-12-08 | BSK-012 | En revisión → Hecho | Bastián | Aprobada junto con decisión `D-15`: adoptar el diseño completo de `propuesta-landing-comercial/blandskron-cl-landing-v2.html` (Manual de marca v1.0, 8 soluciones, Casos según `D-03`) y alinear `roadmap/` + `BSK-010..012`. |
| 2026-12-08 | BSK-013 | Listo para tomar → En curso | Gemini | Alinea `roadmap/` y `BSK-010..012` al diseño v2 e inicia `web/static/icons/sprite.svg` + `whatsapp-glyph.svg`. |
| 2026-12-08 | BSK-013 | En curso → En revisión | Gemini | Crea `web/static/icons/sprite.svg` (23 símbolos `< 1 KB` con `currentColor`) y `web/static/brand/whatsapp-glyph.svg`, alinea fuentes (Manrope + Inter + Plex Mono, 81,9 KiB), `tokens.css` y `base.css` a `blandskron-cl-landing-v2.html`, y verifica en navegador y 15 pruebas. |
