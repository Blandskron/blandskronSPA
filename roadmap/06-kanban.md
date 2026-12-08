# 06 · Tablero kanban

Rutas relativas a la raíz del repo `blandskronSPA/`. «.com» se refiere a `blandskron-web-2026/blandskron/` (mientras exista) o al repositorio resguardado en BSK-001.

Tamaños: **S** ≤ 2 h · **M** ≤ 1 día · **L** ≤ 3 días. **[DUEÑO]** = la ejecuta o aprueba Bastián.

## Tablero

| Backlog | Listo para tomar | En curso | En revisión | Hecho |
| --- | --- | --- | --- | --- |
| BSK-015 … BSK-017 · BSK-030 … BSK-034 · BSK-041 … BSK-050 · BSK-056 … BSK-060 · BSK-062 … BSK-091 | BSK-001 [DUEÑO] · BSK-002 [DUEÑO] · BSK-003 [DUEÑO] · BSK-004 [DUEÑO] · BSK-013 · BSK-014 · BSK-021 · BSK-022 · BSK-023 · BSK-024 · BSK-025 · BSK-040 · BSK-055 · BSK-061 | | BSK-012 | BSK-020 · BSK-010 · BSK-011 |

> Para mover una tarjeta, edita esta tabla y agrega una línea al **Registro** al final del archivo.

### Épicas

| Épica | Tarjetas | Objetivo |
| --- | --- | --- |
| E0 Preparación | 001–004 | Nada se pierde y nadie queda bloqueado. |
| E1 Sistema Cota | 010–017 | Tokens, fuentes, íconos, separador, logo, guía y skill. |
| E2 Base Django | 020–025 | Proyecto en `web/`, seguro, con CI y documentación. |
| E3 Plantillas | 030–034 | Base, cabecera, pie, componentes y formularios. |
| E4 Páginas | 040–050 | Contenido y páginas públicas. |
| E5 Contacto | 055–058 | Leads, formulario, correos y WhatsApp. |
| E6 Calidad pública | 060–063 | SEO, redirecciones, accesibilidad y rendimiento. |
| E7 QA | 070–072 | Pruebas y revisión anti-IA. |
| E8 Despliegue | 080–082 | Staging, producción y postlanzamiento. |
| E9 Limpieza | 090–091 | Repo final solo con el Django .cl. |

---

## E0 · Preparación

### BSK-001 · Resguardar el Django personal (.com) en su propio repositorio [DUEÑO]
- **Tamaño:** S · **Depende de:** — · **Bloquea:** 091 y todo lo que copie del .com si el árbol cambia.
- **Contexto:** `blandskron-web-2026/` no es un repo git, está sin seguimiento dentro del repo del .cl y contiene `blandskron/.env` (secretos) y `blandskron/db_blandskron.sqlite3`.
- **Pasos:**
  1. Copiar la carpeta completa **fuera** del repo, por ejemplo a `Documents/blandskron-web-2026/` (copiar, no mover).
  2. En la copia: `git init`; agregar al `.gitignore` las líneas `.env`, `*.sqlite3`, `staticfiles/`, `__pycache__/` y `media/`; verificar con `git status --ignored` que `.env` y la base de datos quedan ignorados.
  3. [DUEÑO] Crear el repo privado `Blandskron/blandskron-web-2026` (D-12), hacer el primer commit y el push.
  4. Verificar en GitHub que no existen `.env` ni `*.sqlite3`.
- **Aceptación:** el repo remoto existe y `git log` tiene 1 o más commits sin secretos. La carpeta original sigue intacta hasta BSK-091.
- **Fuera de alcance:** cambiar el .com.

### BSK-002 · Congelar la versión vanilla [DUEÑO]
- **Tamaño:** S · **Depende de:** — · **Bloquea:** 090
- **Pasos:**
  1. `git switch -c archive/vanilla-final`.
  2. Agregar **solo** los cambios del sitio vanilla (`git add -- src public scripts tests index.html 404.html privacidad terminos eslint.config.mjs`). **No agregar `blandskron-web-2026/`.**
  3. Commit `chore: congela el sitio estático antes de la migración a Django`.
  4. `git tag vanilla-final-2026-12` y [DUEÑO] `git push origin archive/vanilla-final --tags`.
  5. Volver a `main` y crear la rama de trabajo `feat/django-cl` desde `main`.
- **Aceptación:** la rama y el tag existen en el remoto, y `main` sigue igual.

### BSK-003 · Registrar decisiones [DUEÑO]
- **Tamaño:** S · **Depende de:** —
- **Pasos:** responder D-01 a D-14 en [07-decisiones.md](07-decisiones.md). Se puede hacer de a poco; los valores por defecto permiten avanzar.
- **Aceptación:** cada respuesta tiene fecha. Las respuestas que cambian textos se reflejan en [05-contenido.md](05-contenido.md).

### BSK-004 · Reunir activos de marca [DUEÑO]
- **Tamaño:** S · **Depende de:** —
- **Pasos:** entregar en `roadmap/insumos/` (carpeta temporal): logotipo horizontal y símbolo en SVG desde el manual v1.0, fotos (si D-08 es sí) y datos legales (D-04).
- **Aceptación:** existen los SVG o queda anotado que no hay, en cuyo caso se usa el plan B de BSK-015.

---

## E1 · Sistema Cota

### BSK-010 · Fuentes autohospedadas
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [03 §3](03-design-system.md#3-tipografía)
- **Pasos:**
  1. Descargar Archivo (variable `wght`+`wdth`), Source Serif 4 (variable `opsz`+`wght`, normal e itálica) e IBM Plex Mono (400 y 500) desde sus repositorios oficiales o Google Fonts (archivos TTF variables).
  2. Generar el subconjunto latino a WOFF2 con `pyftsubset` (fonttools), usando el rango de [03 §3](03-design-system.md#3-tipografía) y conservando los ejes variables.
  3. Guardar en `web/static/fonts/` con nombres `archivo-var.woff2`, `source-serif-4-var.woff2`, `source-serif-4-italic-var.woff2`, `plex-mono-400.woff2` y `plex-mono-500.woff2`.
  4. Copiar las licencias OFL a `web/static/fonts/licencias/`.
  5. Documentar el comando exacto usado en `web/static/fonts/README.md`.
- **Aceptación:** peso total ≤ 220 KB; los acentos, la ñ y ¿¡ se renderizan bien; no hay peticiones a dominios externos.

### BSK-011 · tokens.css
- **Tamaño:** M · **Depende de:** 010 · **Leer:** [03 §2–§5](03-design-system.md)
- **Pasos:** crear `web/static/css/tokens.css` en `@layer tokens` con los primitivos, los semánticos de los temas claro y oscuro (incluido el bloque `prefers-color-scheme`), la escala tipográfica, el espaciado, el movimiento y los `@font-face` con fallbacks métricos (`size-adjust`, `ascent-override`).
- **Aceptación:** ningún valor literal de color, tamaño o espacio fuera de este archivo en todo `web/static/css/` (verificar con `grep -E '#[0-9a-fA-F]{3,8}' web/static/css/{base,components,pages}.css`, que no debe devolver nada). Los contrastes coinciden con la tabla de 03 §2.1.

### BSK-012 · base.css
- **Tamaño:** M · **Depende de:** 011
- **Pasos:** reset moderno; tipografía de `body`, `h1`–`h3`, `p`, `a` y `em`; `.contenedor`; `.hoja` (retícula 3+9 con regla superior); `:focus-visible`; `.sr-only`; `::selection` con `--acento-tinte`; bloque de `prefers-reduced-motion`.
- **Aceptación:** una página HTML de prueba (en `/_cota/`) muestra la tipografía y la retícula a 320, 768 y 1440 px sin desborde horizontal.

### BSK-013 · Sprite de íconos
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [03 §7](03-design-system.md#7-iconografía)
- **Pasos:** dibujar los 13 íconos en `web/static/icons/sprite.svg` como `<symbol>` con `viewBox="0 0 20 20"`, trazo de 1,5, `stroke-linecap="square"`, `fill="none"` y `stroke="currentColor"`. Copiar `public/brand/whatsapp-glyph.svg` a `web/static/brand/`.
- **Aceptación:** todos se ven en `/_cota/`; no hay `fill` de color fijo; cada `<symbol>` pesa menos de 1 KB.

### BSK-014 · Separador B
- **Tamaño:** S · **Depende de:** 011 · **Leer:** [03 §6.1](03-design-system.md#61-separador-b-patrón-compartido) y el `_section-separator.html` del .com
- **Pasos:** crear `web/templates/components/_separador.html` copiando el `path` **exacto** del .com y sus estilos en `components.css` (líneas sólidas con topes, color `--acento-deco`, sin `filter`).
- **Aceptación:** comparar lado a lado con el .com: misma silueta y proporción 17×31; sin degradado ni sombra; `aria-hidden="true"`.

### BSK-015 · Logotipo en SVG
- **Tamaño:** S · **Depende de:** 004
- **Pasos:** a) Si BSK-004 entregó un SVG, optimizarlo (sin metadatos), reemplazar los rellenos por `currentColor` y guardarlo en `web/static/brand/logo.svg` y `simbolo.svg`. b) **Plan B:** usar `public/brand/blandskron-360.webp` y `-720.webp` y, en tema claro, aplicar `filter: invert(1)` solo al `<img>` del logo. Esta es la única excepción a la prohibición de `filter`, y debe documentarse. Generar `favicon.svg` desde el `path` del separador (símbolo B) y `apple-touch-icon.png` de 180 px.
- **Aceptación:** el logo se lee bien en ambos temas y el favicon aparece en la pestaña.

### BSK-016 · Página de referencia `/_cota/`
- **Tamaño:** M · **Depende de:** 012, 013, 014, 033, 034
- **Pasos:** vista `core.cota`, que devuelve 404 si `DEBUG=False`, y plantilla `core/cota.html` con la paleta, la escala tipográfica, el espaciado y cada componente de 03 §6 con sus estados (hover y foco se simulan con clases `.es-hover` y `.es-foco` solo en esta página).
- **Aceptación:** la página existe; la prueba `test_cota_404_en_produccion` está en verde.

### BSK-017 · Skill del sistema de diseño
- **Tamaño:** S · **Depende de:** 016
- **Pasos:** crear `.agents/skills/blandskron-cl-cota/SKILL.md` con el mismo formato que la skill del .com (frontmatter `name` y `description`), que resuma 03-design-system: dónde están los tokens, los contratos de componentes, la lista de prohibiciones y cómo verificar (tamaños y temas). Debe enlazar a `roadmap/03-design-system.md`.
- **Aceptación:** la skill tiene menos de 120 líneas y todos sus enlaces resuelven.

---

## E2 · Base Django

### BSK-020 · Andamiaje del proyecto en `web/`
- **Tamaño:** M · **Depende de:** — (puede ir en paralelo a E0) · **Leer:** [04 §1–§5](04-arquitectura-django.md)
- **Pasos:**
  1. Crear `web/` con `django-admin startproject config .`, Django 6.0.x fijado.
  2. Crear `web/apps/{core,servicios,casos,contacto}` con `AppConfig` (`name="apps.core"`, `label="core"`, etc.).
  3. Escribir `settings.py` según 04 §5, copiando los patrones de variables de entorno del `settings.py` del .com **sin** blog, editorial, KaTeX ni `widget_tweaks`.
  4. Crear `requirements.txt` (Django, whitenoise, gunicorn y python-dotenv, con versiones fijadas) y `requirements-dev.txt` (ruff, pytest, pytest-django, pytest-playwright, axe-playwright-python y fonttools).
  5. Crear `example.env` con todas las variables de 04 §5 y valores ficticios.
  6. Crear `pyproject.toml` con la configuración de ruff (`line-length=110`, reglas `E,F,I,B,UP,DJ`) y pytest (`DJANGO_SETTINGS_MODULE=config.settings`).
  7. Ampliar el `.gitignore` de la raíz con `.env`, `*.sqlite3`, `web/staticfiles/`, `__pycache__/`, `.pytest_cache/` y `.venv/`.
- **Aceptación:** `python manage.py check` y `migrate` funcionan con `.env` copiado de `example.env`, y `pytest` corre (aunque sea con 0 pruebas).

### BSK-021 · Seguridad
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [04 §6](04-arquitectura-django.md#6-seguridad), `.com/blandskron/security.py` y `links.py`
- **Pasos:** `config/security.py` con la CSP de 04 §6 y las cabeceras extra; `apps/core/links.py` adaptado a los hosts del .cl con su filtro de plantilla `es_externo`; ajustes HSTS, cookies, referrer y admin path.
- **Aceptación:** `check --deploy` con `DEBUG=false` y variables de ejemplo sin advertencias, salvo `W021` (HSTS preload), que se documenta; una prueba verifica la presencia exacta de la cabecera CSP.

### BSK-022 · Estáticos
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** WhiteNoise como middleware después de `SecurityMiddleware`; `STORAGES["staticfiles"]` con `CompressedManifestStaticFilesStorage`; `WHITENOISE_MAX_AGE` largo para archivos con hash.
- **Aceptación:** `collectstatic` funciona y un archivo con hash responde con `Cache-Control: max-age=31536000, immutable`.

### BSK-023 · Docker y Passenger
- **Tamaño:** S · **Depende de:** 020 · **Leer:** `Dockerfile`, `docker-compose.yml`, `docker-entrypoint.sh` y `passenger_wsgi.py` del .com
- **Pasos:** adaptar los cuatro archivos a la ruta `web/` y al módulo `config.wsgi`; quitar `libpq-dev` y `build-essential` si no se necesitan; la imagen se llama `blandskron/blandskron-cl`; el entrypoint ejecuta `migrate`, `collectstatic` y gunicorn.
- **Aceptación:** `docker compose up --build` sirve `/` en `127.0.0.1:8000`; `passenger_wsgi.py` importa sin errores (`python -c "import passenger_wsgi"` desde `web/`).

### BSK-024 · CI en GitHub Actions
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** crear `.github/workflows/django.yml` (Python 3.13): instalar dependencias de desarrollo, `ruff check`, `ruff format --check`, `manage.py check --deploy` con variables de ejemplo, `makemigrations --check`, `pytest` (sin E2E) y un job E2E aparte con `playwright install --with-deps chromium`. **No borrar todavía** `quality.yml` (lo borra BSK-090).
- **Aceptación:** el workflow pasa en la rama `feat/django-cl`.

### BSK-025 · AGENTS.md y documentación del proyecto
- **Tamaño:** S · **Depende de:** 020
- **Pasos:** crear `web/README.md` con cómo ejecutar, variables y pruebas, y un `AGENTS.md` nuevo en la raíz (el del vanilla no existe; el del .com sirve de modelo) que explique el propósito (sitio comercial de BLANDSKRON SpA), la lectura prioritaria (`roadmap/`, la skill Cota), los comandos reales, los límites (producción y cPanel solo el dueño) y la definición de hecho del roadmap. **No enlazar archivos inexistentes.**
- **Aceptación:** todos los enlaces Markdown resuelven (comprobado con un script o a mano).

---

## E3 · Plantillas y componentes

### BSK-030 · base.html y `<head>`
- **Tamaño:** M · **Depende de:** 011, 021 · **Leer:** [04 §7](04-arquitectura-django.md#7-plantillas-contrato-de-contexto)
- **Pasos:** `templates/base.html` (`lang="es-CL"`, enlace para saltar al contenido, `<main id="contenido" tabindex="-1">` y los bloques definidos); `partials/_head.html` (charset, viewport, `theme-color` por tema, `theme.js` síncrono, precarga de 2 fuentes, 4 CSS, título, descripción, canónica, robots, OG y Twitter, favicon y `{% block structured_data %}`); context processor `sitio`.
- **Aceptación:** HTML válido (validador W3C sin errores); canónica sin `www`; `SITE_NOINDEX=true` fuerza `noindex`.

### BSK-031 · Cabecera, menú móvil y selector de tema
- **Tamaño:** M · **Depende de:** 030, 013, 015 · **Leer:** [03 §6.14](03-design-system.md#614-cabecera) y `src/navigation.ts` del vanilla (comportamiento a portar)
- **Pasos:** `partials/_header.html`; `static/js/menu.js`, que porta a JS el comportamiento de `navigation.ts` (Escape, cierre al navegar, `focusout` y `pointerdown` fuera); `static/js/theme.js` con 3 estados y la clave `bsk-cl-theme` (D-14); marcado de la página activa con `aria-current`.
- **Aceptación:** sin JS, el menú abre y los enlaces funcionan; con teclado se abre, se recorre y Escape cierra y devuelve el foco; el tema persiste al recargar sin parpadeo.

### BSK-032 · Pie
- **Tamaño:** S · **Depende de:** 030 · **Leer:** [03 §6.15](03-design-system.md#615-pie), [05 §6](05-contenido.md#6-pie)
- **Aceptación:** cuatro columnas en escritorio y una en móvil; enlace cruzado a blandskron.com marcado como externo; año dinámico.

### BSK-033 · Componentes
- **Tamaño:** L · **Depende de:** 012, 013, 014 · **Leer:** [03 §6.2–§6.11, §6.13](03-design-system.md#6-componentes)
- **Pasos:** crear en `templates/components/` `_rotulo_hoja`, `_cota`, `_cajetin`, `_boton`, `_fila_indice`, `_fase`, `_expediente`, `_situacion`, `_faq` y `_aviso` (este último en `partials/_avisos.html`). Cada archivo empieza con un comentario `{# Parámetros: … #}`. El CSS va en `components.css`, en el orden de 03 §6.
- **Aceptación:** todos aparecen en `/_cota/` en ambos temas; ninguno rompe la lista de prohibiciones de 03 §9.

### BSK-034 · Campos de formulario
- **Tamaño:** M · **Depende de:** 033 · **Leer:** [03 §6.12](03-design-system.md#612-formulario)
- **Pasos:** `components/_campo.html`, que renderiza un `BoundField` con etiqueta, ayuda, errores y `aria-describedby`/`aria-invalid` (sin `widget_tweaks`: se usa `field.as_widget(attrs=…)` o un `FORM_RENDERER` con plantillas propias en `templates/django/forms/`); casillas segmentadas para `RadioSelect`; resumen de errores.
- **Aceptación:** un formulario de prueba en `/_cota/` muestra los estados normal, foco, error y deshabilitado, y axe no reporta errores.

---

## E4 · Páginas y contenido

### BSK-040 · Módulo de contenido
- **Tamaño:** M · **Depende de:** 020 · **Leer:** [04 §4.3](04-arquitectura-django.md#43-contenido-sin-modelo-servicioscontentpy), [05](05-contenido.md)
- **Pasos:** `apps/servicios/content.py` con los dataclasses y **todos** los textos de 05 §1–§4. Los textos marcados `[PENDIENTE]` se modelan como `None`, y la plantilla omite el elemento si el valor es `None`. Los datos de tecnología propia se copian de `.com/landing/portfolio.py`.
- **Aceptación:** prueba de que existen 5 servicios con slugs únicos que coinciden con 04 §3; prueba de que no aparece el texto «PENDIENTE» en el contenido.

### BSK-041 · Portada: hero
- **Tamaño:** M · **Depende de:** 033, 040 · **Leer:** [05 §1.1](05-contenido.md#11-hero), [03 §4.2](03-design-system.md#42-retícula)
- **Pasos:** `core/secciones/_hero.html`. En escritorio, el texto va en las columnas 1–7 y el cajetín en las 9–12, alineado con la base del H1. Debajo, la cota a ancho completo. En móvil, el cajetín va después de los CTA. No lleva imagen salvo que D-08 la aporte.
- **Aceptación:** el H1 es el elemento LCP; no hay desborde a 320 px; el `<em>` usa Source Serif itálica.

### BSK-042 · Portada: situaciones · **S** · Depende de 041 · Leer [05 §1.2](05-contenido.md#12-situaciones-hoja-02), [03 §6.10](03-design-system.md#610-situación-problemas)
- **Aceptación:** 6 situaciones, cada una enlazada al servicio correcto; dos columnas en escritorio y una en móvil.

### BSK-043 · Portada: índice de servicios · **M** · Depende de 041 · Leer [05 §1.3](05-contenido.md#13-servicios-hoja-03-idservicios), [03 §6.7](03-design-system.md#67-fila-de-índice-servicios)
- **Aceptación:** filas con enlace expandido sin enlaces anidados; `id="servicios"`; el hover no es la única señal (el foco es visible).

### BSK-044 · Portada: método · **M** · Depende de 041 · Leer [05 §1.4](05-contenido.md#14-cómo-trabajamos-hoja-04), [03 §6.8](03-design-system.md#68-fase-proceso)
- **Aceptación:** 4 fases con cotas; la nota de plazos referenciales está visible; la nota de D-05 solo aparece si está confirmada.

### BSK-045 · Portada: principio y tecnología propia · **M** · Depende de 041 · Leer [05 §1.5–1.6](05-contenido.md#15-principio)
- **Aceptación:** separador B antes del principio; 4 expedientes; los enlaces externos están marcados.

### BSK-046 · Portada: empresa, preguntas y contacto · **M** · Depende de 041, 056 · Leer [05 §1.8–1.10](05-contenido.md#18-empresa-hoja-06-o-07)
- **Pasos:** incluir el formulario parcial de `contacto/_formulario.html` con `action` hacia `/contacto/` y el campo oculto `origen=/`. La numeración de hojas se calcula en la vista según las secciones visibles.
- **Aceptación:** la portada completa recorre las hojas 01 a N sin saltos; las FAQ son `<details>`.

### BSK-047 · Páginas de servicio · **L** · Depende de 040, 033 · Leer [05 §2](05-contenido.md#2-servicios)
- **Pasos:** `servicios:indice` y `servicios:detalle` (404 si el slug no existe), con la plantilla `servicios/detalle.html` según la estructura de 05 §2. El CTA lleva `?necesidad=<clave>` y el formulario lo preselecciona. Incluye un enlace «Otros servicios» a los 4 restantes.
- **Aceptación:** 5 páginas con un title y una description únicos; migas de pan visibles; un H1 por página.

### BSK-048 · Casos · **M** · Depende de 033 · Leer [04 §4.2](04-arquitectura-django.md#42-casoscaso)
- **Pasos:** modelo, migración, admin, vistas y plantillas. La sección de portada y el índice se muestran solo con 2 o más publicados.
- **Aceptación:** pruebas de la restricción `publicado ⇒ autorizado` y del 404 del índice con menos de 2 casos.

### BSK-049 · Páginas legales · **M** · Depende de 030 · Leer [05 §8](05-contenido.md#8-páginas-legales), `privacidad/index.html` y `terminos/index.html` del vanilla, `docs/cumplimiento.md`
- **Pasos:** migrar el texto a `legal/*.html` y aplicar los cambios obligatorios de 05 §8. Crear la página de accesibilidad.
- **Aceptación:** las URLs `/privacidad/` y `/terminos/` responden 200; la política menciona el formulario, sus campos, la finalidad, la conservación (D-09) y los derechos; queda la fecha de actualización. **[DUEÑO] aprueba el texto antes de producción.**

### BSK-050 · Errores · **S** · Depende de 030 · Leer [05 §7](05-contenido.md#7-errores)
- **Pasos:** `handler403/404/500` y la plantilla 503 (servida por la vista `core.mantenimiento` o por el servidor). El 500 no hereda nada que consulte la base de datos.
- **Aceptación:** pruebas de estado y contenido de 404 y 500 con `DEBUG=False`.

---

## E5 · Contacto

### BSK-055 · Modelo Lead y admin · **M** · Depende de 020 · Leer [04 §4.1](04-arquitectura-django.md#41-contactolead)
- **Pasos:** modelo, migración y admin con filtros, búsqueda, edición de `estado` y `notas`, y una acción de exportar CSV (UTF-8 con BOM para Excel); comando `purgar_leads` (D-09).
- **Aceptación:** pruebas del admin (lista y exportación) y del comando con fechas simuladas.

### BSK-056 · Formulario y vistas · **L** · Depende de 055, 034 · Leer [05 §5](05-contenido.md#5-contacto-contacto-y-sección-de-portada), [04 §6](04-arquitectura-django.md#6-seguridad)
- **Pasos:** `ContactoForm` (ModelForm de Lead con los campos de 05 §5, campo trampa `sitio_web` y marca de tiempo firmada); vista con patrón PRG hacia `/contacto/gracias/`, guardando el correo en la sesión para mostrarlo; preselección por `?necesidad=`; límite de 5 por hora por IP con hash; validación de `origen` como ruta interna; `static/js/form.js` (foco en el resumen y bloqueo de doble envío).
- **Aceptación:** pruebas de envío válido (crea el Lead y redirige), inválido (re-render con errores y estado 200), campo trampa (no crea el Lead y responde como éxito), envío en menos de 3 s (rechazado), límite (el 6.º envío se rechaza con un mensaje) y CSRF.

### BSK-057 · Correos · **M** · Depende de 056 · Leer [05 §5](05-contenido.md#5-contacto-contacto-y-sección-de-portada), `_send_contact_emails` del .com
- **Pasos:** `apps/contacto/emails.py` con el acuse (texto y HTML sobrio sin imágenes remotas) y la notificación (texto con el enlace al admin). Si falla el SMTP, se registra con `logger.exception` y se muestra el aviso de 05 §5; el Lead ya está guardado.
- **Aceptación:** pruebas con el backend `locmem` (2 correos, asuntos y `reply_to` correctos) y con un SMTP que falla (el Lead existe y aparece el aviso).

### BSK-058 · WhatsApp y enlaces de contacto · **S** · Depende de 030
- **Pasos:** generar `whatsapp_url` en el context processor (portar la validación de `scripts/site-layout.mjs`); `partials/_whatsapp.html` con un botón fijo solo en escritorio ancho (≥1280 px, como en el vanilla), integrado en Contacto y en el pie en pantallas estrechas. El botón es un cuadrado de 48 px con borde de 1 px, sin pulso ni sombra.
- **Aceptación:** con `BLANDSKRON_WHATSAPP` vacío no aparece ningún enlace de WhatsApp; con un número inválido, el arranque falla con un mensaje claro.

---

## E6 · Calidad pública

### BSK-060 · SEO · **M** · Depende de 041–050 · Leer `docs/seo.md` del vanilla, `.com/blandskron/seo.py`
- **Pasos:** `core/seo.py` con constructores de JSON-LD: `Organization` (`legalName`, `logo`, `email`, `areaServed` Chile, `sameAs` a GitHub y a blandskron.com como `founder` de tipo `Person`), `WebSite`, `Service` por servicio, `FAQPage` en la portada y los servicios y `BreadcrumbList`. Sitemap con `django.contrib.sitemaps` o una vista propia, sin `gracias` ni `_cota`. `robots.txt`, `llms.txt` (descripción de la empresa y sus servicios), `humans.txt` y `security.txt`. Imagen OG de 1200×630 hecha con tokens Cota (papel, H1 en Archivo condensado, cota y logo), en `static/brand/social.png`.
- **Aceptación:** el JSON-LD es válido (prueba con `json.loads` y revisión manual en validator.schema.org); el sitemap incluye las 5 páginas de servicio.

### BSK-061 · Redirecciones y compatibilidad · **S** · Depende de 020
- **Aceptación:** pruebas de 301 para `/index.html`, `/privacidad/index.html` y `/terminos/index.html`, y del host `www` → apex.

### BSK-062 · Auditoría de accesibilidad WCAG 2.2 AA · **M** · Depende de 046, 047, 049, 056 · Leer `docs/accesibilidad.md` del vanilla
- **Pasos:** recorrido con teclado, lector de pantalla (NVDA y Narrator), zoom al 200 % y reflow a 320 px; tamaño de objetivos (2.5.8); foco no oculto (2.4.11). Documentar el resultado en `docs/accesibilidad.md` (nuevo, bajo `web/` o en la raíz).
- **Aceptación:** sin hallazgos abiertos de nivel A o AA, o con cada uno registrado como tarjeta.

### BSK-063 · Rendimiento · **S** · Depende de 046
- **Aceptación:** Lighthouse móvil en staging o en local con `DEBUG=False`: rendimiento ≥ 95 y LCP < 2,0 s; CSS ≤ 40 KB y JS ≤ 6 KB sin comprimir. Resultados anotados en la tarjeta.

---

## E7 · QA

### BSK-070 · Suite de pruebas Django · **M** · Depende de 047, 056 · Leer [04 §8](04-arquitectura-django.md#8-pruebas)
- **Aceptación:** cobertura de `apps/` ≥ 85 % (`pytest --cov`), y todas las rutas de 04 §3 con al menos una prueba.

### BSK-071 · E2E y axe · **M** · Depende de 070
- **Pasos:** `web/tests/e2e/` con pytest-playwright: matriz de 5 anchos × 2 temas para inicio, un servicio, contacto (error y éxito), privacidad y 404; prueba de teclado del menú.
- **Aceptación:** 0 violaciones axe *serious* o *critical*; el job E2E del CI pasa.

### BSK-072 · Revisión anti-IA y de textos · **S** · Depende de 046, 047
- **Pasos:** prueba automática que recorre las plantillas y `content.py` en busca de la lista negra (02 §3.1), de `—` y de las flechas Unicode ↗ → ↓; prueba que busca `gradient`, `backdrop-filter`, `box-shadow`, `drop-shadow` y `border-radius: 9` en CSS (permitida solo la excepción documentada del logo); revisión humana de la lista de 03 §9.
- **Aceptación:** pruebas en verde y la lista de 03 §9 marcada completa en la tarjeta.

---

## E8 · Despliegue

### BSK-080 · Staging [DUEÑO] · **M** · Depende de 070, 071, 049
- **Pasos:** el dueño crea `staging.blandskron.cl` con Python App y autenticación básica; `.env` con `SITE_NOINDEX=true`; `migrate` y `collectstatic`; crear un superusuario; hacer un envío real del formulario.
- **Aceptación:** el sitio responde por HTTPS; el correo de prueba llega; las cabeceras CSP y HSTS están presentes (`curl -I`).

### BSK-081 · Producción y corte [DUEÑO] · **M** · Depende de 080
- **Pasos:** respaldar el document root y el `.htaccess` actuales de blandskron.cl; desplegar la app en el dominio; verificar las redirecciones (BSK-061), `/privacidad/`, `/terminos/`, el sitemap y el formulario; plan de reversión: restaurar el respaldo estático.
- **Aceptación:** checklist completado y anotado en la tarjeta con fecha y hora.

### BSK-082 · Postlanzamiento [DUEÑO] · **S** · Depende de 081
- **Pasos:** Search Console (propiedad de dominio, enviar el sitemap); revisar 404 en los registros a 7 días; pedir el cambio del pie del .com (D-13) en su propio repo.
- **Aceptación:** el sitemap está procesado sin errores.

---

## E9 · Limpieza

### BSK-090 · Eliminar el sitio vanilla · **S** · Depende de 002, 081
- **Pasos:** en la rama de trabajo, `git rm -r` de: `src/`, `public/`, `scripts/`, `tests/`, `config/`, `deploy/`, `index.html`, `404.html`, `privacidad/`, `terminos/`, `package.json`, `package-lock.json`, `vite.config.mjs`, `tsconfig.json`, `eslint.config.mjs`, `playwright.config.mjs`, `.prettierignore`, `.htmlvalidate.json` y `.github/workflows/quality.yml`. Mover a `roadmap/archivo/` los documentos de `docs/` que sirvan de antecedente (auditorías y cumplimiento) y borrar `docs/lighthouse/`. Borrar localmente (no están versionados) `node_modules/`, `dist/`, `release/` y `test-results/`. Reescribir el `README.md` raíz para el proyecto Django y limpiar del `.gitignore` las entradas de Node.
- **Aceptación:** el repo solo contiene `web/`, `roadmap/`, `.agents/`, `.github/`, archivos Docker, `AGENTS.md`, `README.md` y `.gitignore`; CI en verde; el tag `vanilla-final-2026-12` sigue existiendo.

### BSK-091 · Eliminar el Django personal del árbol · **S** · Depende de 001 (verificado), 090
- **Pasos:** confirmar que existe el repo `Blandskron/blandskron-web-2026` y que su último commit coincide con la carpeta local (por ejemplo, `diff -r` excluyendo los archivos ignorados). Recién entonces, borrar `blandskron-web-2026/` del árbol de trabajo (nunca se versionó en este repo). **[DUEÑO] confirma antes de borrar**, porque la carpeta contiene `.env` y una base de datos que no están en GitHub: guardarlos aparte si se necesitan.
- **Aceptación:** `git status` limpio; ninguna referencia a `blandskron-web-2026` en el repo, salvo en `roadmap/`.

---

## Registro

| Fecha | Tarjeta | De → a | Quién | Nota |
| --- | --- | --- | --- | --- |
| 2026-12-08 | — | — | Claude | Roadmap creado. |
| 2026-12-08 | BSK-020 | Listo para tomar → En curso | Gemini | Inicia andamiaje del proyecto Django en `web/`. |
| 2026-12-08 | BSK-020 | En curso → En revisión | Gemini | Crea proyecto Django 6.0.11 en `web/` con apps `core`, `servicios`, `casos` y `contacto`, `settings.py`, `requirements*.txt`, `example.env`, `pyproject.toml` y `.gitignore`. Verificados `check`, `check --deploy` (solo W021), `migrate`, `makemigrations --check`, `ruff` y `pytest` (2 pruebas). |
| 2026-12-08 | BSK-020 | En revisión → Hecho | Bastián | Aprobada al indicar continuar; flujo unificado con push directo a `main`. |
| 2026-12-08 | BSK-010 | Backlog → En curso | Gemini | Desbloqueada por BSK-020; inicia autohospedaje y subconjunto WOFF2 de fuentes. |
| 2026-12-08 | BSK-010 | En curso → En revisión | Gemini | Genera 5 fuentes WOFF2 con subconjunto latino (214,5 KiB ≤ 220 KB), copia 3 licencias OFL, documenta comandos en `web/static/fonts/README.md` y agrega pruebas en `test_fonts.py`. |
| 2026-12-08 | BSK-010 | En revisión → Hecho | Bastián | Aprobada al indicar continuar. |
| 2026-12-08 | BSK-011 | Backlog → En curso | Gemini | Desbloqueada por BSK-010; inicia creación de `web/static/css/tokens.css`. |
| 2026-12-08 | BSK-011 | En curso → En revisión | Gemini | Crea `web/static/css/tokens.css` en `@layer tokens` con primitivos, semánticos claro/oscuro/`prefers-color-scheme`, escala tipográfica, espaciado, movimiento y `@font-face` con fallbacks métricos; agrega `test_tokens.py`. |
| 2026-12-08 | BSK-011 | En revisión → Hecho | Bastián | Aprobada al indicar continuar. |
| 2026-12-08 | BSK-012 | Backlog → En curso | Gemini | Desbloqueada por BSK-011 (junto con BSK-014 en Listo para tomar); inicia `base.css` y vista inicial `/_cota/`. |
| 2026-12-08 | BSK-012 | En curso → En revisión | Gemini | Crea `web/static/css/base.css` en `@layer base` y página `/_cota/` (404 con `DEBUG=False`); revisada en navegador a 320, 390, 768, 1024 y 1440 px en temas claro y oscuro sin desborde horizontal. |
