# Auditoría de accesibilidad WCAG 2.2 AA

- **Sitio evaluado:** `blandskron.cl` (proyecto Django en `web/`)
- **Estándar objetivo:** WCAG 2.2 niveles A y AA
- **Fecha de verificación:** 2026-12-10; alcance ampliado a KronCode y BEAIF el 2026-12-13
- **Resultado:** 0 hallazgos abiertos de nivel A o AA · 0 violaciones *serious* o *critical* en `axe-core`

## Alcance revisado

- Portada (`/`) en tema claro y oscuro (`320 px`, `390 px`, `768 px`, `1024 px`, `1440 px`)
- Índice y detalle de soluciones (`/servicios/`, `/servicios/<slug>/`)
- Tecnología propia (`/tecnologia-propia/`) y Empresa (`/empresa/`)
- Contacto y confirmación (`/contacto/`, `/contacto/gracias/`)
- Páginas legales (`/privacidad/`, `/terminos/`, `/accesibilidad/`)
- KronCode (`/kroncode`, `/en/kroncode` y sus 7 secciones en cada idioma) y BEAIF (`/beaif/`, `/en/beaif/` y sus 13 páginas interiores en cada idioma)
- Guía visual de componentes (`/_cota/` en `DEBUG=True`) y páginas de error (`403`, `404`, `500`, `503`)

## Criterios verificados

| Criterio WCAG 2.2 | Nivel | Estado | Evidencia técnica |
| --- | --- | --- | --- |
| 1.1.1 Contenido no textual | A | Cumple | Logotipo con `alt="Blandskron"`; íconos SVG decorativos y separador B con `aria-hidden="true"`; botón flotante de WhatsApp con `aria-label`. |
| 1.3.1 Información y relaciones | A | Cumple | Landmarks `<header>`, `<nav aria-label>`, `<main id="contenido">`, `<footer>`; un `<h1>` por vista; `<fieldset>`/`<legend>` para chips; `<ol>`/`<ul>`/`<dl>` semánticos. |
| 1.4.3 Contraste mínimo | AA | Cumple | Verificado por pruebas automáticas en [test_tokens.py](../apps/core/tests/test_tokens.py) para tema claro y oscuro (`>= 4.5:1` texto normal, `>= 3:1` grande/UI). |
| 1.4.10 Reflow (320 px) | AA | Cumple | Comprobado automáticamente en Playwright (`320` a `1440 px`, claro/oscuro) con `scrollWidth <= clientWidth` (0 px de desborde horizontal). |
| 1.4.11 Contraste no textual | AA | Cumple | Bordes de campos (`--line-strong`), chips seleccionados (`--accent` / `--on-accent`), foco (`--accent-text`) y estados de error (`--signal-err`) verificados en ambos temas. |
| 2.1.1 Teclado | A | Cumple | Cabecera, conmutador de tema, menú móvil (`Escape` cierra y devuelve foco al botón), pestañas WAI-ARIA de industrias (`Arrow*`, `Home`, `End`), `<details>` de FAQ y formulario operables solo con teclado. |
| 2.4.1 Evitar bloques | A | Cumple | Enlace `.skip` («Saltar al contenido») hacia `#contenido` con `tabindex="-1"`, visible al recibir foco. |
| 2.4.2 Titulado de páginas | A | Cumple | Cada ruta (incluidas las 8 soluciones) define `<title>` y `<meta name="description">` únicos y descriptivos. |
| 2.4.7 Foco visible | AA | Cumple | `:focus-visible` global con `outline: 2px solid var(--accent-text)` y `outline-offset` en `base.css` y `components.css`. |
| 2.5.8 Tamaño del objetivo | AA | Cumple | Botones (`min-height: 3.25rem`), chips (`min-height: 2.75rem`), conmutador de tema (`44×44 px`) y enlace flotante de WhatsApp (`48×48 px`) superan el mínimo de `24×24 px`. |
| 3.1.1 Idioma de la página | A | Cumple | `<html lang="es-CL">` en las plantillas base y autónomas (`500`, `503`). Las páginas en inglés de KronCode y BEAIF declaran `lang="en"`, y sus selectores de idioma declaran `lang` y `hreflang`. |
| 3.3.1 / 3.3.2 / 3.3.3 Errores y etiquetas | A/AA | Cumple | `core_forms.widget_accesible` inyecta `aria-invalid="true"` y `aria-describedby`; `#form-error-summary` con `role="alert"` y foco automático en `form.js`; validación funcional sin JS. |
| 2.3.3 Animación por interacciones | AAA (buena práctica) | Cumple | `prefers-reduced-motion: reduce` pausa el rotador del hero, el marquee de tecnologías, las transiciones y la aparición `.reveal`. |

## Límites de la evaluación

Esta matriz resume una evaluación propia y no equivale a una certificación WCAG. Faltan pruebas con lectores de pantalla y en Firefox y WebKit. El detalle está en [kron.md](kron.md#resultados-y-límites).

## Verificación automatizada continua

Las suites [`test_e2e_sitio.py`](../tests/e2e/test_e2e_sitio.py), [`test_products.py`](../tests/e2e/test_products.py) y [`test_beaif.py`](../tests/e2e/test_beaif.py) ejecutan **Playwright Chromium** junto a `axe-playwright-python` sobre los 5 anchos (`320`, `390`, `768`, `1024`, `1440` px) × 2 temas (`light`, `dark`), tanto localmente (`python -m pytest tests/e2e`) como en CI ([`.github/workflows/django.yml`](../../.github/workflows/django.yml)).
