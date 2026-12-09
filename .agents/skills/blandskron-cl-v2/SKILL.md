---
name: blandskron-cl-v2
description: Guía rápida del sistema de diseño Blandskron Corporativo v2 (Manual de marca v1.0) para blandskron.cl en Django. Úsala al crear o modificar plantillas HTML, hojas CSS o scripts de interfaz en web/.
---

# Sistema de diseño · Blandskron Corporativo v2

Fuente normativa completa: [`roadmap/03-design-system.md`](../../../roadmap/03-design-system.md).

## 1. Arquitectura de estilos y tokens

El CSS vive en `web/static/css/` bajo el orden estricto `@layer tokens, base, components, pages;`:

- [`tokens.css`](../../../web/static/css/tokens.css): **único archivo que puede contener colores hexadecimales `#...`**. Define `@font-face` autohospedadas (`Manrope`, `Inter`, `IBM Plex Mono`), primitivos del Manual v1.0 (`--brand-purple: #4A148C`, `--brand-deep: #2E0B59`, `--violet-700: #6D28D9`, `--violet-400: #A78BFA`) y tokens semánticos (`--bg`, `--surface`, `--text`, `--muted`, `--accent`, `--accent-text`, `--line`, `--feature`) para modo claro, modo oscuro y `@media (prefers-color-scheme: dark)`.
- [`base.css`](../../../web/static/css/base.css): reset, tipografía jerárquica (`.h-xl`, `.h-l`, `.lead`, `.eyebrow`), contenedor `.wrap` (`1280px`), secciones `.sec`, `:focus-visible`, `.skip`, `.sr-only`, `.reveal` y `prefers-reduced-motion: reduce`.
- [`components.css`](../../../web/static/css/components.css): componentes reutilizables (`.btn`, `.header`, `.hero`, `.pipeline`, `.solutions`, `.pillars`, `.ind`, `.models`, `.platforms`, `.cases`, `.trust`, `.insights`, `.talent`, `.band`, `.form`, `.chips`, `.aviso`, `.footer`).
- [`pages.css`](../../../web/static/css/pages.css): ajustes puntuales de páginas interiores (`.pagina-interior-cabecera`, `.migas`).

## 2. Contratos de plantillas y componentes

- Layout raíz: [`web/templates/base.html`](../../../web/templates/base.html) + [`_head.html`](../../../web/templates/partials/_head.html), [`_header.html`](../../../web/templates/partials/_header.html), [`_avisos.html`](../../../web/templates/partials/_avisos.html), [`_footer.html`](../../../web/templates/partials/_footer.html) y [`_whatsapp.html`](../../../web/templates/partials/_whatsapp.html) (botón flotante `.wa-flotante`, solo si hay `BLANDSKRON_WHATSAPP`).
- Componentes reutilizables (`web/templates/components/`):
  - `_logo.html` (`href`, `lazy`)
  - `_separador.html` (símbolo B `17×31`, `aria-hidden="true"`)
  - `_eyebrow.html` (`texto`)
  - `_boton.html` (`texto`, `href`, `variante`: `primary` | `ghost` | `link`, `icono`)
  - `_solucion_card.html` (`solucion`)
  - `_plataforma_card.html` (`plataforma`)
  - `_caso_card.html` (`caso`)
  - `_campo.html` (`field`, `estilo`: `estandar` | `chips` | `consentimiento`, `full`, `disabled`) y `_resumen_errores.html` (`form`).
- Contacto (`web/templates/contacto/`): [`_formulario.html`](../../../web/templates/contacto/_formulario.html) (`form`; reutilizable en portada, con `data-contact-form`, trampa `.honeypot` y consentimiento con enlace a `/privacidad/`) y `_lista_contacto.html`. Las páginas con formulario cargan [`form.js`](../../../web/static/js/form.js) en `{% block scripts %}`.
- Iconografía: `<svg aria-hidden="true"><use href="{% static 'icons/sprite.svg' %}#<id>"/></svg>` ([`sprite.svg`](../../../web/static/icons/sprite.svg)) y [`whatsapp-glyph.svg`](../../../web/static/brand/whatsapp-glyph.svg).

## 3. Reglas obligatorias (CSP, accesibilidad y contenido)

1. **CSP estricta (`'self'`):** prohibido usar atributos `style="..."` o manejadores `on*="..."` en línea en cualquier plantilla HTML, ni cargar fuentes o scripts desde CDN externos.
2. **Tokens puros:** ningún color hexadecimal `#...` fuera de `tokens.css` (validado en `test_tokens.py`).
3. **Progresivo y accesible:** mantener `.no-js` funcional sin ocultar contenido esencial, respetar `prefers-reduced-motion: reduce`, asociar errores de formulario con `aria-invalid="true"` y `aria-describedby`, y marcar enlaces externos con `es_externo` (`rel="noopener noreferrer"`).
4. **Datos reales:** no publicar marcadores `[...]` ni `PENDIENTE`; la sección Casos solo se muestra con `≥ 2` casos publicados y autorizados (`D-03`).

## 4. Cómo verificar cambios visuales

1. Con `DJANGO_DEBUG=true`, revisar [`/_cota/`](../../../web/templates/core/cota.html) y las vistas afectadas en `?tema=light` y `?tema=dark`.
2. Comprobar ausencia de desborde horizontal en los 5 anchos: `320`, `390`, `768`, `1024` y `1440` px.
3. Ejecutar desde `web/`: `ruff check .`, `ruff format --check .`, `manage.py check --deploy`, `manage.py collectstatic --noinput` y `pytest`.
