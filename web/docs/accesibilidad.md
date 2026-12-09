# Auditoría de accesibilidad WCAG 2.2 AA (`BSK-062`)

- **Sitio evaluado:** `blandskron.cl` (proyecto Django en `web/`)
- **Estándar objetivo:** WCAG 2.2 niveles A y AA
- **Fecha de verificación:** 2026-12-09
- **Resultado:** 0 hallazgos abiertos de nivel A o AA

## Alcance revisado

- Portada (`/`) en tema claro y oscuro (`320 px`, `390 px`, `768 px`, `1024 px`, `1440 px`)
- Índice y detalle de soluciones (`/servicios/`, `/servicios/<slug>/`)
- Tecnología propia (`/tecnologia-propia/`) y Empresa (`/empresa/`)
- Contacto y confirmación (`/contacto/`, `/contacto/gracias/`)
- Páginas legales (`/privacidad/`, `/terminos/`, `/accesibilidad/`)
- Guía visual de componentes (`/_cota/` en `DEBUG=True`) y páginas de error (`403`, `404`, `500`, `503`)

## Criterios verificados

| Criterio WCAG 2.2 | Nivel | Estado | Evidencia técnica |
| --- | --- | --- | --- |
| 1.1.1 Contenido no textual | A | Cumple | Logotipo con `alt="Blandskron"`; íconos SVG decorativos y separador B con `aria-hidden="true"`; botón flotante de WhatsApp con `aria-label`. |
| 1.3.1 Información y relaciones | A | Cumple | Landmarks `<header>`, `<nav aria-label>`, `<main id="contenido">`, `<footer>`; un `<h1>` por vista; `<fieldset>`/`<legend>` para chips; `<ol>`/`<ul>`/`<dl>` semánticos. |
| 1.4.3 Contraste mínimo | AA | Cumple | Verificado por pruebas automáticas en [test_tokens.py](../apps/core/tests/test_tokens.py) para tema claro y oscuro (`>= 4.5:1` texto normal, `>= 3:1` grande/UI). |
| 1.4.10 Reflow (320 px) | AA | Cumple | Comprobado en navegador a `320×800` en `/`, `/_cota/`, `/contacto/` y `/servicios/ia-generativa-y-agentes/` con `scrollWidth <= clientWidth` (0 px de desborde horizontal). |
| 1.4.11 Contraste no textual | AA | Cumple | Bordes de campos (`--line-strong`), chips seleccionados (`--accent` / `--on-accent`), foco (`--accent-text`) y estados de error (`--signal-err`) verificados en ambos temas. |
| 2.1.1 Teclado | A | Cumple | Cabecera, conmutador de tema, menú móvil (`Escape` cierra y devuelve foco al botón), pestañas WAI-ARIA de industrias (`Arrow*`, `Home`, `End`), `<details>` de FAQ y formulario operables solo con teclado. |
| 2.4.1 Evitar bloques | A | Cumple | Enlace `.skip` («Saltar al contenido») hacia `#contenido` con `tabindex="-1"`, visible al recibir foco. |
| 2.4.2 Titulado de páginas | A | Cumple | Cada ruta (incluidas las 8 soluciones) define `<title>` y `<meta name="description">` únicos y descriptivos. |
| 2.4.7 Foco visible | AA | Cumple | `:focus-visible` global con `outline: 2px solid var(--accent-text)` y `outline-offset` en `base.css` y `components.css`. |
| 2.5.8 Tamaño del objetivo | AA | Cumple | Botones (`min-height: 3.25rem`), chips (`min-height: 2.75rem`), conmutador de tema (`44×44 px`) y enlace flotante de WhatsApp (`48×48 px`) superan el mínimo de `24×24 px`. |
| 3.1.1 Idioma de la página | A | Cumple | `<html lang="es-CL">` en todas las plantillas base y autónomas (`500`, `503`). |
| 3.3.1 / 3.3.2 / 3.3.3 Errores y etiquetas | A/AA | Cumple | `core_forms.widget_accesible` inyecta `aria-invalid="true"` y `aria-describedby`; `#form-error-summary` con `role="alert"` y foco automático en `form.js`; validación funcional sin JS. |
| 2.3.3 Animación por interacciones | AAA (buena práctica) | Cumple | `prefers-reduced-motion: reduce` pausa el rotador del hero, el marquee de tecnologías, las transiciones y la aparición `.reveal`. |

## Hallazgos resueltos durante la auditoría

1. **Desborde horizontal en cabecera móvil a 320 px** (resuelto en E3): ajustados anchos y gaps de `.brand img` y `.menu-btn` bajo `26.25rem`.
2. **Desborde horizontal en botón largo de detalle de solución a 320 px** (resuelto en E4): `.btn` admite `max-width: 100%` y salto de línea limpio (`white-space: normal`).

## Próxima verificación automatizada

En `BSK-071` se incorporará la ejecución continua con `pytest-playwright` y `axe-playwright-python` en CI (`.github/workflows/django.yml`) sobre 5 anchos × 2 temas.
