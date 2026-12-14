---
name: blandskron-cl-v2
description: Guía rápida del sistema de diseño Blandskron Corporativo v2 (Manual de marca v1.0) para blandskron.cl en Django. Úsala al crear o modificar plantillas HTML, hojas CSS o scripts de interfaz en web/.
---

# Sistema de diseño · Blandskron Corporativo v2

Referencia de accesibilidad: [`web/docs/accesibilidad.md`](../../../web/docs/accesibilidad.md). Guía visual viva (en `DEBUG=True`): `/_cota/`.

## 1. Arquitectura de estilos y tokens

El CSS vive en `web/static/css/` bajo el orden estricto `@layer tokens, base, components, pages;`:

- [`tokens.css`](../../../web/static/css/tokens.css): **único archivo que puede contener colores hexadecimales `#...`**. Define `@font-face` autohospedadas (`Manrope`, `Inter`, `IBM Plex Mono`), primitivos del Manual v1.0 (`--brand-purple: #4A148C`, `--brand-deep: #2E0B59`, `--violet-700: #6D28D9`, `--violet-400: #A78BFA`) y tokens semánticos (`--bg`, `--surface`, `--text`, `--muted`, `--accent`, `--accent-text`, `--line`, `--feature`) para modo claro, modo oscuro y `@media (prefers-color-scheme: dark)`.
- [`base.css`](../../../web/static/css/base.css): reset, tipografía jerárquica (`.h-xl`, `.h-l`, `.lead`, `.eyebrow`), contenedor `.wrap` (`1280px`), secciones `.sec`, `:focus-visible`, `.skip`, `.sr-only`, `.reveal` y `prefers-reduced-motion: reduce`.
- [`components.css`](../../../web/static/css/components.css): componentes reutilizables (`.btn`, `.header`, `.hero`, `.pipeline`, `.solutions`, `.pillars`, `.ind`, `.models`, `.platforms`, `.cases`, `.trust`, `.insights`, `.talent`, `.band`, `.form`, `.chips`, `.aviso`, `.wa-flotante`, `.footer`).
- [`pages.css`](../../../web/static/css/pages.css): estilos de páginas interiores (`.pagina-interior-cabecera`, `.migas`, `.detalle-grid`, `.faq-lista`, `.legal-doc`, `.error-box`).

## 2. Contratos de plantillas y componentes

- Layout raíz: [`base.html`](../../../web/templates/base.html) + [`_head.html`](../../../web/templates/partials/_head.html), [`_header.html`](../../../web/templates/partials/_header.html), [`_avisos.html`](../../../web/templates/partials/_avisos.html), [`_footer.html`](../../../web/templates/partials/_footer.html) y [`_whatsapp.html`](../../../web/templates/partials/_whatsapp.html) (botón flotante `.wa-flotante`, solo si hay `BLANDSKRON_WHATSAPP`).
- Componentes reutilizables (`web/templates/components/`):
  - `_logo.html` (`href`, `lazy`)
  - `_separador.html` (símbolo B `17×31`, `aria-hidden="true"`)
  - `_tema.html` (botón único de tema `#theme-btn`, etiquetas bilingües en `data-label-claro` y `data-label-oscuro`)
  - `_eyebrow.html` (`texto`)
  - `_boton.html` (`texto`, `href`, `variante`: `primary` | `ghost` | `link`, `icono`)
  - `_solucion_card.html` (`solucion`)
  - `_plataforma_card.html` (`plataforma`)
  - `_caso_card.html` (`caso`)
  - `_campo.html` (`field`, `estilo`: `estandar` | `chips` | `consentimiento`, `full`, `disabled`) y `_resumen_errores.html` (`form`).
- Contacto (`web/templates/contacto/`): [`_formulario.html`](../../../web/templates/contacto/_formulario.html) (`form`; reutilizable en portada, con `data-contact-form`, trampa `.honeypot` y consentimiento con enlace a `/privacidad/`) y `_lista_contacto.html`. Las páginas con formulario cargan [`form.js`](../../../web/static/js/form.js) en `{% block scripts %}`.
- Secciones especiales (KronCode, BEAIF): extender [`especial/base.html`](../../../web/templates/especial/base.html) con el contexto `especial` (`nombre`, `inicio`, `descripcion`, `nav`, `cta`, `columnas`, `idioma` y `pie` opcional). Header y footer propios, estilos en [`especial.css`](../../../web/static/css/especial.css) y enlaces con `especial/_enlace.html` (`href`, `texto`, `clase`: `especial-link` | `especial-nav-link` | `especial-chip`). Sin subrayado: el indicador es color, peso, icono o borde.
- BEAIF: datos en [`apps/beaif/content.py`](../../../web/apps/beaif/content.py) y `content_en.py` (`/en/beaif/`, textos de interfaz en `t`), mantenimiento en [`docs/beaif/README.md`](../../../web/docs/beaif/README.md), estilos en [`beaif.css`](../../../web/static/css/beaif.css). Documentos base en `web/guias/beaif/` con el diseño de las guías (`.campo`, `.campos`, `.control` para completar, nunca corchetes); `guias/generar.py beaif [códigos]` produce PDF y DOCX (y XLSX para registros, desde `guias/registros_beaif.py`) en `static/beaif/`, y las descargas aparecen solas cuando el archivo existe.
- Iconografía: `<svg aria-hidden="true"><use href="{% static 'icons/sprite.svg' %}#<id>"/></svg>` ([`sprite.svg`](../../../web/static/icons/sprite.svg)) y [`whatsapp-glyph.svg`](../../../web/static/brand/whatsapp-glyph.svg).

## 3. Reglas obligatorias (CSP, accesibilidad y contenido)

1. **CSP estricta (`'self'`):** prohibido usar atributos `style="..."` o manejadores `on*="..."` en línea en cualquier plantilla HTML, ni cargar fuentes o scripts desde CDN externos.
2. **Tokens puros:** ningún color hexadecimal `#...` fuera de `tokens.css` (validado en `test_tokens.py` y `test_qa_rutas_y_consistencia.py`).
3. **Progresivo y accesible:** mantener `.no-js` funcional sin ocultar contenido esencial, respetar `prefers-reduced-motion: reduce`, asociar errores de formulario con `aria-invalid="true"` y `aria-describedby`, y abrir enlaces externos HTTP(S) con `target="_blank" rel="noopener noreferrer"` y aviso `sr-only` (filtro `es_externo`, `_boton.html` o `especial/_enlace.html`). Los internos, `mailto:` y descargas propias no llevan `target`. Lo verifica `test_enlaces.py`.
4. **Datos reales:** no publicar marcadores `[...]` ni `PENDIENTE`; la sección Casos solo se muestra con `≥ 2` casos publicados y autorizados.

## 4. Cómo verificar cambios visuales

1. Con `DJANGO_DEBUG=true`, revisar [`/_cota/`](../../../web/templates/core/cota.html) y las vistas afectadas en `?tema=light` y `?tema=dark`.
2. Ejecutar desde `web/`: `ruff check .`, `ruff format --check .`, `manage.py check --deploy`, `manage.py collectstatic --noinput`, `pytest apps` y `pytest tests/e2e` (5 anchos `320/390/768/1024/1440` × 2 temas con `axe-playwright-python`).
