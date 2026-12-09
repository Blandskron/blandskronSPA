# 03 · Sistema de diseño «Blandskron Corporativo v2»

Especificación normativa extraída del diseño aprobado en [`propuesta-landing-comercial/blandskron-cl-landing-v2.html`](../propuesta-landing-comercial/blandskron-cl-landing-v2.html) (**Manual de marca Blandskron v1.0**, decisión `D-15`), adaptada a producción en Django con fuentes autohospedadas, CSS por capas sin valores literales sueltos y CSP estricta sin estilos ni scripts en línea.

## 1. Principios

1. **Claridad ejecutiva.** Tema claro limpio (`#FFFFFF` / `#F6F6F8`) por defecto cuando no hay preferencia oscura del sistema, y tema oscuro profundo (`#090909` / `#0E0E11`) con alto contraste.
2. **Acento institucional.** Púrpura de marca (`#4A148C` / `#2E0B59`) en modo claro y violeta accesible (`#6D28D9` / `#A78BFA` / `#C4B5FD`) en modo oscuro.
3. **Jerarquía tipográfica definida.** **Manrope** para titulares, botones y navegación destacada; **Inter** para lectura e interfaz; **IBM Plex Mono** para cejas (`eyebrow`), numeración, estados y metadatos técnicos.
4. **Progresivo y accesible.** Todo el contenido es legible sin JavaScript (`.no-js` muestra elementos sin ocultar); con `prefers-reduced-motion: reduce` se desactivan animaciones continuas, rotadores y transiciones largas.
5. **CSP estricta.** Cero `style="..."` en plantillas HTML, cero `onclick` en línea y cero peticiones a Google Fonts u otros CDN externos.

## 2. Color (`web/static/css/tokens.css`)

### 2.1 Primitivos del Manual de marca v1.0

| Token | Hex | Rol |
| --- | --- | --- |
| `--brand-purple` | `#4A148C` | Púrpura principal de marca (modo claro: botones, texto de acento y bloques destacados). Contraste 11,9:1 sobre `#FFFFFF`. |
| `--brand-deep` | `#2E0B59` | Púrpura profundo (hover primario en claro, superficie destacada en oscuro). |
| `--brand-white` | `#FFFFFF` | Blanco puro (fondo principal claro y texto sobre acento). |
| `--brand-black` | `#090909` | Negro corporativo (texto principal en claro y fondo principal en oscuro). |
| `--violet-700` | `#6D28D9` | Botón primario en modo oscuro (contraste ≥ 6,3:1 con `#FFFFFF`). |
| `--violet-600` | `#7C3AED` | Hover de botón primario en modo oscuro. |
| `--violet-400` | `#A78BFA` | Texto e íconos de acento en modo oscuro (contraste 7,7:1 sobre `#090909`). |
| `--violet-300` | `#C4B5FD` | Detalles secundarios sobre bloques `.feature` / `.band` púrpura. |
| `--neutral-50` | `#F6F6F8` | Fondo alterno claro (`--bg-alt`). |
| `--neutral-100` | `#F3F3F6` | Superficie secundaria clara (`--surface-2`). |
| `--neutral-200` | `#E5E5EA` | Línea divisoria clara (`--line`). |
| `--neutral-300` | `#C9C9D2` | Borde fuerte claro (`--line-strong`). |
| `--neutral-600` | `#5A5A66` | Texto secundario claro (`--muted`, contraste 6,8:1 sobre `#FFFFFF`). |
| `--neutral-500` | `#6E6E7A` | Metadatos tenues en claro (`--faint`). |
| `--dark-alt` | `#0E0E11` | Fondo alterno oscuro (`--bg-alt`). |
| `--dark-surface` | `#111115` | Superficie de tarjeta en oscuro (`--surface`). |
| `--dark-surface-2` | `#16161B` | Superficie secundaria en oscuro (`--surface-2`). |
| `--dark-line` | `#25252C` | Línea divisoria en oscuro (`--line`). |
| `--dark-line-strong` | `#3A3A44` | Borde fuerte en oscuro (`--line-strong`). |
| `--dark-text` | `#F5F5F7` | Texto principal en oscuro (`--text`, contraste 18,3:1 sobre `#090909`). |
| `--dark-muted` | `#A3A3AF` | Texto secundario en oscuro (`--muted`, contraste 8,0:1 sobre `#090909`). |
| `--dark-faint` | `#8A8A96` | Texto tenue en oscuro (`--faint`). |
| `--purple-tint-light` | `#F1EAFA` | Fondo suave de acento en claro (`--accent-soft`). |
| `--signal-ok-light` / `--signal-ok-dark` | `#1E6F3D` / `#6EE7B7` | Estado de éxito. |
| `--signal-err-light` / `--signal-err-dark` | `#C0261A` / `#FCA5A5` | Error de validación (contraste ≥ 5,6:1). |
| `--signal-warn-light` / `--signal-warn-dark` | `#8A5A00` / `#FCD34D` | Advertencia informativa. |

### 2.2 Tokens semánticos

Las hojas `base.css`, `components.css` y `pages.css` **solo** consumen custom properties definidas en `tokens.css` (`--bg`, `--bg-alt`, `--surface`, `--surface-2`, `--line`, `--line-strong`, `--text`, `--muted`, `--faint`, `--accent`, `--accent-hover`, `--accent-text`, `--accent-soft`, `--on-accent`, `--feature`, `--feature-2`, `--sep-line`, `--header-bg`, `--shadow`, `--logo-filter`, `--signal-ok`, `--signal-err`, `--signal-warn`). Ningún color hexadecimal `#...` puede aparecer fuera de `tokens.css`.

El tema activo se aplica en `<html data-theme="light|dark">` mediante `theme.js` cargado en `<head>` (clave `localStorage`: `bsk-cl-theme`, con soporte de 3 modos: `system`, `light`, `dark` o alternancia rápida accesible). Cuando no hay `data-theme` forzado, `@media (prefers-color-scheme: dark)` aplica automáticamente los tokens oscuros sobre `:root:not([data-theme="light"])`.

## 3. Tipografía

| Rol | Familia | Archivos WOFF2 locales | Pesos y uso |
| --- | --- | --- | --- |
| Titulares y acciones (`--display`) | **Manrope** | `manrope-var.woff2` (`wght` 200–800) | 700–800 en H1–H4, botones, enlaces `.link`, pestañas y métricas; 500–700 en navegación. |
| Cuerpo e interfaz (`--body`) | **Inter** | `inter-var.woff2` (`opsz` 14–32, `wght` 400–600) | 400 en párrafos (`17px`, `line-height: 1.6`), 500–600 en etiquetas de formulario y navegación. |
| Datos y cejas (`--mono`) | **IBM Plex Mono** | `plex-mono-400.woff2`, `plex-mono-500.woff2` | 400 y 500 en `.eyebrow`, numeración `01`–`08`, etiquetas técnicas, estados y encabezados de pie. |

- Todas las fuentes tienen licencia **SIL OFL 1.1** en `web/static/fonts/licencias/`, subconjunto latino con soporte completo del español (`áéíóúñü¿¡«»·©`) y cifras tabulares (`tnum`), con peso total ≤ 220 KB (actualmente ~82 KiB).
- Precarga en `<head>` de `manrope-var.woff2` e `inter-var.woff2`. `font-display: swap` y `@font-face` de fallback métrico (`Manrope Fallback` e `Inter Fallback` sobre Arial) para evitar saltos de composición (`CLS < 0,05`).

### 3.1 Escala tipográfica

- `--t-xs`: `0.75rem` (12px · metadatos mono, tags, encabezados de pipeline y pie)
- `--t-sm`: `0.8125rem` (13px · `.eyebrow`, barra utilitaria, numeración `.num`)
- `--t-meta`: `0.90625rem` (14.5px · etiquetas de campos, chips, notas)
- `--t-ui`: `0.9375rem` (15px · navegación, enlaces secundarios, listas de pie)
- `--t-card`: `0.96875rem` (15.5px · descripciones en tarjetas)
- `--t-btn`: `1rem` (16px · botones y controles de formulario)
- `--t-base`: `1.0625rem` (17px · texto base del `body`)
- `--t-lead`: `clamp(1.125rem, 1.4vw, 1.3125rem)` (18–21px · entradillas `.lead`, `max-width: 60ch`)
- `--t-h4`: `1.1875rem` (19px · pasos de ciclo de vida)
- `--t-h3`: `clamp(1.375rem, 2vw, 1.75rem)` (22–28px · títulos de tarjeta)
- `--t-h2`: `clamp(2.125rem, 4.4vw, 4rem)` (34–64px · `.h-l`, `font-weight: 800`, `line-height: 1.02`, `letter-spacing: -0.04em`)
- `--t-h1`: `clamp(2.75rem, 7vw, 6.75rem)` (44–108px · `.h-xl`, `font-weight: 800`, `line-height: 0.95`, `letter-spacing: -0.045em`)

## 4. Espacio, retícula y forma

- **Contenedor (`.wrap` / `.contenedor`):** `max-width: var(--max)` (`1280px`), relleno lateral `var(--pad)` (`clamp(20px, 5vw, 72px)`).
- **Espaciado vertical de sección (`.sec`):** `padding-block: var(--sec)` (`clamp(88px, 11vw, 150px)`), `scroll-margin-top: 90px`.
- **Escala de espacio (base 4 px):** `--e-0` (0), `--e-1` (4px), `--e-2` (8px), `--e-3` (12px), `--e-4` (16px), `--e-5` (24px), `--e-6` (32px), `--e-7` (48px), `--e-8` (64px), `--e-9` (96px).
- **Radios:** `--r-xs: 2px`, `--r-sm: 8px`, `--r: 10px`, `--r-md: 12px`, `--r-lg: 16px`, `--r-xl: 18px`, `--r-2xl: 20px`, `--r-pill: 999px`, `--r-full: 50%`.
- **Curva de movimiento:** `--ease: cubic-bezier(0.2, 0.7, 0.1, 1)`, duraciones `--m-fast: 200ms`, `--m-normal: 250ms`, `--m-medium: 350ms`.

## 5. Componentes (`web/templates/components/` y `partials/`)

1. **Separador Blandskron (`components/_separador.html`, `.sep`)**: dos líneas `.sep-line` con gradiente sutil hacia `--sep-line` y el símbolo B (`17×31`, `viewBox="0 0 17 31"`) en el centro con `aria-hidden="true"`.
2. **Ceja de sección (`components/_eyebrow.html`, `.eyebrow`)**: línea horizontal de `22×2px` + texto en `IBM Plex Mono` mayúsculas con `letter-spacing: 0.06em` y color `--accent-text`.
3. **Botones y enlaces (`components/_boton.html`, `.btn`, `.btn-primary`, `.btn-ghost`, `.link`)**: altura mínima `52px` (`44px` en cabecera), ícono de flecha SVG con desplazamiento suave en hover y `:focus-visible` de `2px`.
4. **Barra utilitaria y cabecera (`partials/_header.html`, `.util`, `.header`)**: barra superior con ubicación, enlace a Talento, enlace a `blandskron.com` y Contacto; cabecera `sticky` con `backdrop-filter: saturate(1.4) blur(8px)`, logotipo (invertido con `--logo-filter` en claro o SVG con `currentColor`), navegación principal, selector de tema, CTA «Agenda una reunión» y menú móvil accesible con Escape y cierre al navegar.
5. **Hero con diagrama Agente + RAG y métricas (`.hero`, `.pipeline`, `.proof`)**: titular `.h-xl` con `.accent`, frase rotativa accesible, entradilla, acciones, diagrama de 5 etapas (Fuentes corporativas → Indexación y permisos → RAG → Agente con herramientas → Resultado operativo) y tira `.proof` de 4 hitos verificables (`8`, `7`, `1.0.4`, `CL`).
6. **Cuadrícula de soluciones (`.solutions`, `.sol`)**: 4×2 celdas con borde compartido, barra superior animada en hover, número `01`–`08`, título, resumen, etiquetas tipo píldora y enlace a la página de detalle `/servicios/<slug>/` (o contacto).
7. **Pilares y ciclo de vida de IA agéntica (`.pillars`, `.pillar`, `.pillar.feature`, `.lifecycle`)**: 3 tarjetas (Conocimiento · RAG, Acción · Agentes y Control · Gobierno de IA destacada en `--feature`) + 5 etapas numeradas (`01` Descubrir a `05` Operar).
8. **Pestañas de industrias (`.ind`, `.tablist`, `.tab`, `.panel`, `.uses`)**: patrón WAI-ARIA `tablist` / `tab` / `tabpanel` con navegación por flechas, `Home`/`End` y renderizado SSR completo en HTML para funcionar también sin JS.
9. **Modelos de prestación TI (`.models`, `.model`)**: 4 tarjetas con ícono en recuadro `--accent-soft`, título, descripción y bloque «Ideal para».
10. **Plataformas propias Blandskron Lab (`.platforms`, `.plat`, `.plat.feature`, `.plat.brand-card`)**: grilla de 6 columnas con Agnara (destacada en `--feature`) y KronDocs a 3 columnas (`span 3`), seguidas de KronFlow, KronShield y KronForge a 2 columnas (`span 2`).
11. **Casos (`.cases`, `.case`)**: tarjetas de caso con sector, título y `<dl>` (Desafío, Solución y Resultado opcional). Se renderiza únicamente con ≥ 2 casos publicados y autorizados (`D-03`).
12. **Confianza y tecnologías (`.trust`, `.certs`, `.marquee`)**: certificaciones verificables del equipo fundador con enlace a `blandskron.com/credenciales/` + banda de tecnologías (pausada con `prefers-reduced-motion: reduce`).
13. **Insights (`.insights`, `.post`)**: 3 tarjetas enlazadas a `blandskron.com/blog/`.
14. **Talento y banda Principio (`.talent`, `.values`, `.band`)**: bloque de cultura/postulación + banda púrpura con el Principio Blandskron y CTA.
15. **Contacto y campos de formulario (`components/_campo.html`, `contacto/_formulario.html`, `.contact`, `.form`, `.field`, `.chips`, `.consent`)**: formulario Django real con CSRF, validación accesible (`aria-invalid`, `aria-describedby`, resumen de errores), chips de radio para «¿Qué te interesa?», campo trampa (`.honeypot`), marca temporal firmada y límite de envíos. Lista lateral de canales en `contacto/_lista_contacto.html`.
16. **Avisos (`partials/_avisos.html`) y Pie (`partials/_footer.html`, `.footer`)**: barra de estado `role="status"` / `role="alert"` y pie de 5 columnas (Marca, Soluciones, Servicios TI, Empresa, Contacto + línea legal).
17. **WhatsApp flotante (`partials/_whatsapp.html`, `.wa-flotante`)**: botón circular fijo abajo a la derecha (`--accent` / `--on-accent`) con el glifo `whatsapp-glyph.svg`, texto `.sr-only` y apertura en otra pestaña. Solo se renderiza si `BLANDSKRON_WHATSAPP` está configurado; se oculta al imprimir y sin transición con `prefers-reduced-motion`.

## 6. Iconografía (`web/static/icons/sprite.svg`)

Sprite SVG externo servido desde `/static/icons/sprite.svg` (compatible con CSP `img-src 'self' data:`), todos con `fill="none"` (salvo `simbolo-b` que usa `fill="currentColor"`) y `stroke="currentColor"`, sin colores fijos y `< 1 KB` por `<symbol>`:

- Del diseño `blandskron-cl-landing-v2.html`: `flecha-der`, `ok`, `simbolo-b` (`viewBox="0 0 17 31"`), `documento`, `capas`, `buscar`, `agente`, `rayo`, `equipo`, `engranaje`, `caja`, `brujula`, `sol`, `luna`.
- De interfaz, navegación y formularios: `flecha-abajo`, `externo`, `correo`, `menu`, `cerrar`, `mas`, `alerta`, `monitor`, `descargar`.
- Glifo oficial de WhatsApp aparte en `web/static/brand/whatsapp-glyph.svg`.

## 7. Estructura de archivos CSS y JS

```
web/static/
  css/
    tokens.css       # @layer tokens: @font-face y todas las custom properties (único archivo con #hex)
    base.css         # @layer base: reset, tipografía, contenedor .wrap/.contenedor, utilidades, foco y reduced-motion
    components.css   # @layer components: todos los componentes §5
    pages.css        # @layer pages: ajustes específicos de páginas interiores (servicios, empresa, legal, errores)
  js/
    theme.js         # <head> síncrono (sin inline script para cumplir CSP): aplica data-theme antes de pintar
    site.js          # defer: cabecera scrolled, menú móvil, frase rotativa, aparición reveal y tabs de industrias
    form.js          # defer (solo en /contacto/): foco en resumen de errores, bloqueo de doble envío y reactivación al volver (bfcache)
  fonts/  icons/  brand/  img/
```

## 8. Página de referencia `/_cota/`

Disponible solo con `DEBUG=True` (404 en producción). Muestra la paleta, tipografía, retícula, íconos del sprite y componentes en tema claro y oscuro.
