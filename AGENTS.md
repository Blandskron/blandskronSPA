# AGENTS.md · BLANDSKRON.cl

Guía operativa **Agent-First** para trabajar en el sitio comercial de **BLANDSKRON SpA** (`https://blandskron.cl`), construido en **Django 6.0** y **Python 3.13** dentro de [`web/`](web/README.md).

> No confundir con `blandskron.com` (sitio personal del fundador Bastián Landskron, primera persona singular). En `blandskron.cl` habla **BLANDSKRON SpA** en primera persona plural y tuteando al lector.

---

## Mapa rápido para agentes

1. **README raíz:** [`README.md`](README.md) — Visión general del producto y puesta en marcha.
2. **Guía técnica Django:** [`web/README.md`](web/README.md) — Estructura de apps, variables de entorno y comandos.
3. **Sistema de diseño (Skill):** [`.agents/skills/blandskron-cl-v2/SKILL.md`](.agents/skills/blandskron-cl-v2/SKILL.md) — Tokens CSS, capas, componentes y verificación visual.
4. **Accesibilidad:** [`web/docs/accesibilidad.md`](web/docs/accesibilidad.md) — Matriz WCAG 2.2 nivel AA.
5. **Despliegue:** [`web/docs/despliegue.md`](web/docs/despliegue.md) — Checklist de Docker y cPanel / Passenger.
6. **Productos (KronCode, KronFlow, KronPlan) y BEAIF:** [`web/docs/kroncode/README.md`](web/docs/kroncode/README.md) y [`web/docs/beaif/README.md`](web/docs/beaif/README.md) — Decisiones vigentes, mantenimiento y publicación de cada sección especial.
7. **Roadmap vigente · Etapa 1 SEO:** [`web/docs/etapa-1/README.md`](web/docs/etapa-1/README.md) y [`tareas.md`](web/docs/etapa-1/tareas.md) — Auditoría, ciclos, Gantt, decisiones pendientes y fichas SEO-E1. Léelo antes de tomar una tarea SEO-E1. Ninguna página, sección ni componente se elimina sin confirmación del usuario.

---

## Arquitectura y rutas principales

- **`web/config/`:** `settings.py` (configuración por entorno), `urls.py` (incluye `handler403`/`404`/`500`), `security.py` (`CanonicalHostMiddleware` `www` → canónico y `SecurityHeadersMiddleware` con CSP estricta), `whatsapp.py` (validación E.164) y `context_processors.py` (`SITIO`, `casos_visibles`).
- **`web/apps/core/`:** `/` (portada), `/empresa/`, `/cultura/` (cultura, modelo laboral y talento; contenido en `cultura.py`), `/privacidad/`, `/terminos/`, `/accesibilidad/`, `/_cota/` (solo `DEBUG=True`), `seo.py` (JSON-LD), `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/humans.txt`, `/.well-known/security.txt`, redirecciones `301` de `.html` legados y manejadores de error (`500.html` autónoma sin BD).
- **`web/apps/servicios/`:** `content.py` (dataclasses inmutables con las 8 soluciones, diagrama Agente + RAG, 6 industrias, 4 modelos TI y 7 plataformas Lab), `/servicios/`, `/servicios/<slug>/` y `/tecnologia-propia/`.
- **`web/guias/`:** fuentes de las guías PDF de la portada y de los documentos base de BEAIF (`guias/beaif/`). Tras editarlas ejecuta `guias/generar.py [guias|beaif]` y versiona juntos la fuente y los PDF/DOCX/XLSX de `web/static/guias/` o `web/static/beaif/`.
- **`web/apps/beaif/`:** BLANDSKRON Enterprise AI Framework en `/beaif/` y `/en/beaif/`. `content.py` y `content_en.py` concentran pilares, documentos, plantillas, registros, referencias verificadas y textos de interfaz. En inglés, las páginas y la guía 00 están traducidas, y las demás descargas se mantienen en español. Las descargas aparecen solo si el archivo existe en `static/beaif/`. Usa el layout especial de `templates/especial/`.
- **`web/apps/casos/`:** modelo `Caso` con `CheckConstraint(publicado ⇒ autorizado_por_cliente)`, admin y vistas `/casos/` y `/casos/<slug>/` (devuelven `404` y se ocultan de la portada mientras existan `< 2` casos publicados).
- **`web/apps/contacto/`:** modelo `Lead`, admin con exportación CSV UTF-8 con BOM sanitizada, comando `purgar_leads` (retención 24 meses), `ContactoForm` con anti-spam (`services.py`), vistas PRG `/contacto/` y `/contacto/gracias/`, y correos SMTP tolerantes a fallos (`emails.py`).

---

## Reglas firmes

1. **Secretos:** nunca leas, imprimas ni commitees `.env`, `*.sqlite3` ni credenciales. Usa [`web/example.env`](web/example.env) solo como inventario con placeholders.
2. **Producción:** espera una solicitud explícita del usuario para desplegar o modificar cPanel, DNS o servidores productivos. Después, describe el cambio y pide confirmación. Actúa solo cuando el usuario la confirme. Una autorización de push a main no autoriza cambios en producción.
3. **CSP estricta (`'self'`):** cero `style="..."` en línea, cero manejadores `on*="..."` en plantillas y cero CDN externos (fuentes, scripts o analítica).
4. **Tokens puros:** ningún color hexadecimal `#...` fuera de [`web/static/css/tokens.css`](web/static/css/tokens.css). Capas obligatorias: `@layer tokens, base, components, pages;`.
5. **Contenido verificable:** nunca publicar métricas inventadas ni marcadores `[...]`/`PENDIENTE`. La sección Casos se muestra solo con `≥ 2` casos reales publicados y autorizados.
6. **Git:** flujo `rama → develop → main`. Crea cada rama desde `develop` y abre su pull request hacia `develop`. `main` solo recibe pull requests desde `develop` (lo exige el control «Origen del PR a main»), con los tres controles de CI aprobados y merge commit, nunca squash ni rebase, para que `develop` y `main` no diverjan. Borra la rama al integrarla. Usa mensajes en español y conserva el tráiler `Co-authored-by` del agente en cada commit y en el squash. No muevas etiquetas de entrega. El sitio estático anterior vive en `vanilla-final`.

---

## Comandos de verificación (desde `web/`)

> **Windows 11:** Smart App Control puede bloquear ejecutables sin firmar en `.venv\Scripts\*.exe`. Invoca siempre mediante `.\.venv\Scripts\python.exe -m <módulo>`.

```powershell
Set-Location web
$py = ".\.venv\Scripts\python.exe"

& $py -m ruff check .
& $py -m ruff format --check .
& $py manage.py check --deploy
& $py manage.py makemigrations --check --dry-run
& $py manage.py collectstatic --noinput
& $py -m pytest apps
& $py -m pytest tests/e2e
```

---

## Definición de hecho

Todo cambio de código o interfaz debe pasar antes de commitear:

1. `ruff check .` y `ruff format --check .` sin errores.
2. `manage.py check --deploy` sin errores, con variables de producción como las de [CI](.github/workflows/django.yml) (única advertencia aceptada: `security.W021` por `SECURE_HSTS_PRELOAD=False`). Con un `.env` de desarrollo aparecen además avisos de HTTPS, cookies y `DEBUG`.
3. `manage.py makemigrations --check --dry-run` sin migraciones pendientes.
4. `pytest apps` (rutas, modelos, seguridad, CSP, tokens, consistencia y enlaces Markdown) y `pytest tests/e2e` (Playwright + axe-core en 5 anchos × 2 temas, 0 violaciones *serious*/*critical*) en verde.
5. `manage.py collectstatic --noinput` exitoso si se modificaron archivos estáticos (`web/staticfiles/` fuera de git).

## KronDesignSystem · contrato de integración

La referencia oficial para fundamentos compartidos es [KronDesignSystem](https://github.com/Blandskron/KronDesignSystem). Consulta el [roadmap y procedimiento](web/docs/kron.md) antes de actualizar el paquete. Desde la raíz ejecuta `npm ci --ignore-scripts`, `npm run build` y `npm test`. Versiona el lock y el bloque generado de tokens.css juntos. Producción consume los estáticos ya preparados.

Prima el Manual v1.0. Conserva morado corporativo y profundo, Manrope, Inter, IBM Plex Mono, temas, logo y separador B. Protege _separador.html, su SVG 17×31, gradientes, posición y semántica decorativa. No actives la raíz global de la alfa ni sustituyas controles sin demostrar equivalencia visual, de teclado y de estados. Compara ambas matrices antes de aceptar una actualización.
