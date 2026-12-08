# 03 · Sistema de diseño «Cota»

**Cota** es la línea con la que un plano técnico indica una medida. El sistema traduce la idea de marca, *software a medida, medido antes de construirlo*, a un lenguaje de documento técnico: papel, tinta de grafito, cobre, cotas, cajetines y hojas numeradas. El tema oscuro no es «negro con brillo», sino un **cianotipo**, el plano azul de ingeniería.

Este documento es normativo. Si una plantilla necesita algo que no está aquí, se agrega primero a este documento (en la misma tarea) y después se usa.

## 1. Principios

1. **Documento, no espectáculo.** La página debe sentirse como un expediente bien hecho: ordenado, numerado y legible. Nada flota, brilla ni orbita.
2. **La medida como adorno.** El único recurso decorativo propio es la cota (línea con topes y una medida). Cada cota debe decir algo verdadero: un plazo, una fase o un alcance.
3. **Bordes en lugar de sombras.** La jerarquía sale de la tinta, el grosor de línea y el espacio. Sin `box-shadow`, sin `blur` y sin degradados.
4. **Asimetría editorial.** Rótulo en una columna estrecha a la izquierda y contenido en la ancha. Nada de héroes centrados con dos botones.
5. **Un acento.** El cobre se usa poco: enlaces, foco, cotas y separador. Nunca en fondos grandes.
6. **Español primero.** Todos los rótulos, también los decorativos, en español.

## 2. Color

### 2.1 Primitivos

| Token | Hex | Uso |
| --- | --- | --- |
| `--papel-50` | `#F6F4EE` | Fondo de página (claro). |
| `--papel-100` | `#EDEAE1` | Superficie alterna y bandas. |
| `--papel-200` | `#E0DCD0` | Líneas suaves y fondos de campos deshabilitados. |
| `--grafito-900` | `#1A1A17` | Texto principal, líneas fuertes y botón primario. |
| `--grafito-700` | `#3A3934` | Texto secundario. |
| `--grafito-500` | `#6B6960` | Metadatos y leyendas. Contraste de 5,0:1 sobre papel-50. |
| `--cobre-600` | `#A4471F` | Enlaces, foco y texto de acento. Contraste de 5,4:1 sobre papel-50 y 5,0:1 sobre papel-100. |
| `--cobre-500` | `#C2582A` | **Solo decorativo**: cotas, separador, topes y texto de 24 px o más. Su contraste con texto blanco es 4,45:1, así que no sirve para botones con texto pequeño. |
| `--cobre-100` | `#F1DED3` | Tinte de selección y fondo de aviso informativo. |
| `--ciano-950` | `#10243A` | Fondo de página (oscuro). |
| `--ciano-900` | `#163049` | Superficie alterna (oscuro). |
| `--ciano-700` | `#2E4C6B` | Líneas (oscuro). |
| `--ciano-100` | `#E8EEF4` | Texto principal (oscuro). 13,5:1. |
| `--ciano-300` | `#A9BBCD` | Texto secundario (oscuro). 8,0:1. |
| `--cobre-300` | `#E8895C` | Acento (oscuro). 6,1:1 sobre ciano-950. |
| `--senal-ok` | `#2F6B3F` / oscuro `#8FD0A0` | Mensaje de éxito. |
| `--senal-error` | `#A3261B` / oscuro `#F29A8F` | Errores de formulario. |
| `--senal-aviso` | `#8A5A00` / oscuro `#E9C46A` | Advertencias. |

### 2.2 Semánticos (los únicos que usan las plantillas)

```css
:root,
:root[data-theme="light"] {
  color-scheme: light;
  --fondo: var(--papel-50);
  --fondo-alterno: var(--papel-100);
  --tinta: var(--grafito-900);
  --tinta-2: var(--grafito-700);
  --tinta-3: var(--grafito-500);
  --linea: var(--papel-200);
  --linea-fuerte: var(--grafito-900);
  --acento: var(--cobre-600);
  --acento-deco: var(--cobre-500);
  --acento-tinte: var(--cobre-100);
  --boton-fondo: var(--grafito-900);
  --boton-tinta: var(--papel-50);
  --foco: var(--cobre-600);
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --fondo: var(--ciano-950);
  --fondo-alterno: var(--ciano-900);
  --tinta: var(--ciano-100);
  --tinta-2: var(--ciano-300);
  --tinta-3: var(--ciano-300);
  --linea: var(--ciano-700);
  --linea-fuerte: var(--ciano-100);
  --acento: var(--cobre-300);
  --acento-deco: var(--cobre-300);
  --acento-tinte: #2A2F3A;
  --boton-fondo: var(--ciano-100);
  --boton-tinta: var(--ciano-950);
  --foco: var(--cobre-300);
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { /* mismos valores que [data-theme="dark"] */ }
}
```

El atributo `data-theme` lo fija `theme.js` antes de la primera pintura, con el mismo comportamiento que el .com: `system`, `light` o `dark`, guardado en `localStorage` con la clave `bsk-cl-theme`.

## 3. Tipografía

| Rol | Familia | Ejes y pesos | Por qué |
| --- | --- | --- | --- |
| Titulares y UI | **Archivo** (Omnibus-Type, Buenos Aires) | Variable `wght` 100–900 y `wdth` 62–125. Titulares en `wdth` 75 y `wght` 600; UI en `wdth` 100 y `wght` 500. | Grotesca de raíz industrial y latinoamericana. El ancho condensado da carácter de rótulo técnico sin parecer plantilla. |
| Lectura | **Source Serif 4** | Variable `opsz` 8–60 y `wght` 400–600, más itálica 400. | Las entradillas y párrafos largos en serifa dan tono editorial y se alejan del «todo en Inter». |
| Datos | **IBM Plex Mono** | 400 y 500 estáticas. | Cotas, números de hoja, cajetín y etiquetas. Solo datos, nunca párrafos. |

- Todas tienen licencia OFL. Se autohospedan como WOFF2 con subconjunto latino (`U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215`) en `static/fonts/` y con las licencias en `static/fonts/licencias/`.
- Se precargan solo Archivo y Source Serif 4 en normal. `font-display: swap`. Fallbacks con métricas ajustadas (`size-adjust`) para Arial y Georgia.
- **Prohibido en el .cl:** Poppins, Inter, Manrope, JetBrains Mono, Space Grotesk y cualquier fuente desde Google Fonts CDN.

### 3.1 Escala (fluida, base de 17 px en escritorio)

| Token | Valor | Uso |
| --- | --- | --- |
| `--t-meta` | `0.8125rem` (13 px) Plex Mono | Rótulos, cotas, cajetín, etiquetas. `letter-spacing: 0.02em`. Sin mayúsculas sostenidas. |
| `--t-chico` | `0.9375rem` | Notas y leyendas. |
| `--t-base` | `clamp(1rem, 0.96rem + 0.2vw, 1.0625rem)` | Párrafo en Archivo (UI) o Source Serif (lectura). `line-height: 1.6`. |
| `--t-entrada` | `clamp(1.1875rem, 1.05rem + 0.6vw, 1.375rem)` | Entradillas en Source Serif. `line-height: 1.5`. |
| `--t-h3` | `clamp(1.25rem, 1.1rem + 0.7vw, 1.5rem)` | Archivo `wdth` 100, `wght` 600. |
| `--t-h2` | `clamp(1.875rem, 1.3rem + 2.4vw, 3rem)` | Archivo `wdth` 75, `wght` 600, `line-height: 1.05`. |
| `--t-h1` | `clamp(2.625rem, 1.4rem + 5vw, 5.25rem)` | Archivo `wdth` 72, `wght` 650, `line-height: 0.98`, `letter-spacing: -0.01em`. |
| `--t-cifra` | `clamp(2.5rem, 2rem + 2vw, 3.5rem)` | Números grandes de fase. Plex Mono 400 con `font-variant-numeric: tabular-nums`. |

- Medida máxima de párrafo: `62ch`. Entradillas: `48ch`.
- Énfasis dentro de un titular: **sin color ni degradado**. Se usa Source Serif itálica en el mismo tamaño (`<em>`), en la misma tinta.

## 4. Espacio, retícula y forma

### 4.1 Espaciado (base de 4 px, patrón compartido con el .com)

`--e-1: 4px · --e-2: 8px · --e-3: 12px · --e-4: 16px · --e-5: 24px · --e-6: 32px · --e-7: 48px · --e-8: 64px · --e-9: 96px · --e-10: 128px`

- Separación entre secciones: `clamp(var(--e-8), 10vw, var(--e-10))`.
- Separación entre rótulo y titular: `var(--e-3)`.

### 4.2 Retícula

- Contenedor: `max-width: 1240px`, márgenes laterales `clamp(16px, 5vw, 64px)`.
- 12 columnas con calles de 24 px (≥1024 px), 6 columnas (≥640 px) y 4 columnas (<640 px).
- **Patrón de sección («hoja»)**: columnas 1–3 para el rótulo de hoja y columnas 4–12 para el titular y el contenido. Por debajo de 1024 px, el rótulo queda encima del titular.
- Cada sección empieza con una **regla superior** de 1 px `--linea-fuerte`, que ocupa todo el contenedor. No se usan fondos de cuadrícula ni papel milimetrado.

### 4.3 Forma

- `border-radius: 0` en todo. Única excepción: el anillo de foco, que sigue el borde.
- Bordes: 1 px `--linea-fuerte` para componentes protagonistas (botones, cajetín, campos) y 1 px `--linea` para divisiones internas.
- Sombras: ninguna. `box-shadow` solo se permite como anillo de foco alternativo en campos.
- Opacidades decorativas: no se usan. Si se necesita un tono, se usa un token.

## 5. Movimiento

- Duraciones: `--m-rapido: 120ms` y `--m-normal: 180ms`. Curva `cubic-bezier(0.2, 0, 0, 1)`.
- Solo se animan el subrayado de enlaces (`text-decoration-thickness` o `background-size`), la inversión de color del botón al pasar el puntero, la apertura de `<details>` y el cambio de tema (color de fondo y de texto).
- **No hay animaciones de aparición al hacer scroll**, parallax, contadores animados, carruseles ni cursores personalizados.
- Con `prefers-reduced-motion: reduce`, todas las transiciones duran 0 ms.

## 6. Componentes

Cada componente es un `{% include %}` en `web/templates/components/` con los parámetros documentados en la cabecera del archivo, más su CSS en `web/static/css/components.css` con nombres BEM en español (`.cajetin__campo`).

### 6.1 Separador B (patrón compartido)

Proviene de `blandskron-web-2026/blandskron/templates/landing/partials/_section-separator.html`. **El `path` del SVG se copia tal cual (17×31).**

```html
<!-- components/_separador.html -->
<div class="separador" aria-hidden="true">
  <span class="separador__linea"></span>
  <span class="separador__marca"><svg width="17" height="31" viewBox="0 0 17 31" focusable="false"><path d="(path original)" fill="currentColor"/></svg></span>
  <span class="separador__linea"></span>
</div>
```

| Propiedad | .com (origen) | .cl (Cota) |
| --- | --- | --- |
| Línea | Degradado transparente → violeta → transparente | 1 px sólido `--linea-fuerte`, con un tope vertical de 9 px en el extremo exterior de cada línea (como una cota). |
| Símbolo | Violeta con `drop-shadow` | `--acento-deco`, sin filtros y con opacidad 1. |
| Hueco | 28×34 px | Igual: 28×34 px, `gap: var(--e-4)`. |
| Uso | Entre secciones | Como máximo **3 veces por página**, entre bloques de cambio de tema. Nunca dos seguidos, ni pegado a una regla de sección: si hay separador, la sección siguiente no dibuja su regla superior. |

### 6.2 Rótulo de hoja

Sustituye a los rótulos «01 / QUÉ HACEMOS».

```
Hoja 02 de 07          ← Plex Mono, --t-meta, --tinta-3
Servicios              ← Archivo 500, --t-chico, --tinta
```

- La numeración la calcula la plantilla con `forloop` o con una variable de contexto. No se escribe a mano.
- Va en las columnas 1–3 y se alinea con la primera línea del titular.

### 6.3 Cota

Elemento firma. Indica una medida real.

```
|◄──────────── 1 a 2 semanas ────────────►|
```

- Línea de 1 px `--acento-deco`, topes verticales de 9 px y flechas abiertas de 5 px dibujadas en SVG (no con caracteres Unicode).
- Etiqueta centrada en Plex Mono `--t-meta` `--tinta-2`, con fondo `--fondo` para cortar la línea.
- Variantes: `horizontal` (por defecto) y `vertical` (al costado de una lista de fases en escritorio).
- Parámetros del include: `medida` (texto, obligatorio), `variante` y `etiqueta_accesible` (si la cota aporta información, se expone como texto visible y no se oculta a lectores de pantalla).

### 6.4 Cajetín

El recuadro de datos de un plano. Se usa en el hero (datos de la empresa), en cada caso o expediente y en el pie.

```
┌──────────────────────┬──────────────┐
│ Razón social         │ Sede         │
│ BLANDSKRON SpA       │ Santiago, CL │
├──────────────────────┼──────────────┤
│ Rubro                │ Respuesta    │
│ Ingeniería software  │ 2 días háb.  │
├──────────────────────┴──────────────┤
│ Fundador · Bastián Landskron ↗ .com │
└─────────────────────────────────────┘
```

- Es un `<dl>` en una retícula de 2 columnas, con borde exterior de 1 px `--linea-fuerte` y divisiones internas de 1 px `--linea`.
- Las etiquetas (`<dt>`) van en Plex Mono `--t-meta` `--tinta-3` y los valores (`<dd>`) en Archivo 500 `--t-base`.
- En móvil pasa a 1 columna. Ancho mínimo de celda: 140 px.

### 6.5 Botones y enlaces

| Variante | Estilo | Hover / foco |
| --- | --- | --- |
| `boton--primario` | Fondo `--boton-fondo`, texto `--boton-tinta`, Archivo 600, `wdth` 100, 48 px de alto, `padding-inline: var(--e-5)`, flecha SVG a la derecha. | Hover: fondo `--acento`, texto `--papel-50`, y la flecha se desplaza 3 px. Foco: `outline: 2px solid var(--foco); outline-offset: 3px`. |
| `boton--secundario` | Transparente, borde de 1 px `--linea-fuerte`, texto `--tinta`. | Hover: fondo `--tinta`, texto `--fondo` (inversión). |
| `enlace` | Texto `--acento`, subrayado de 1 px con `text-underline-offset: 0.2em`. | Hover: subrayado de 2 px. Visitado: igual. |
| `enlace--externo` | Como `enlace`, con un ícono `externo` de 12 px y el texto «(abre en otra pestaña)» solo para lectores de pantalla. | — |

- Área táctil mínima: 44×44 px.
- No se usan «↗», «→» ni «↓» como caracteres. Todas las flechas vienen del sprite.

### 6.6 Etiqueta

Plex Mono `--t-meta`, borde de 1 px `--linea`, `padding: 2px 8px`, sin radio, en minúsculas o en tipo oración. Se usa solo para tecnologías y estados («Publicado · 1.0.4»). Máximo 5 por bloque.

### 6.7 Fila de índice (servicios)

Los servicios se presentan como el **índice de un documento**, no como tarjetas.

```
01   Software a medida                         Aplicaciones web, APIs y sistemas…     Ver servicio →
──────────────────────────────────────────────────────────────────────────────────────────────────
02   Inteligencia artificial aplicada          Asistentes que consultan…             Ver servicio →
```

- Retícula de la fila: número (col 1, Plex Mono `--t-cifra` reducido a `--t-h3`), nombre (cols 2–5, `--t-h3`), descripción y lista «Entregamos» (cols 6–10) y enlace (cols 11–12, alineado a la derecha).
- Toda la fila es clicable mediante el patrón de enlace expandido (`::after` sobre el `<a>` del nombre), sin anidar enlaces.
- Hover: el fondo de la fila pasa a `--fondo-alterno` y el número a `--acento`.
- En móvil, el contenido se apila y el número queda a la izquierda del nombre.

### 6.8 Fase (proceso)

- Número grande en Plex Mono (`--t-cifra`), título en `--t-h3` y texto en Source Serif.
- Debajo, una **cota** con la duración referencial.
- En escritorio, 4 columnas unidas por una línea continua de 1 px a la altura de los números. En móvil, una lista vertical con cota vertical a la izquierda.

### 6.9 Expediente (caso o tecnología propia)

- Cajetín superior (Cliente o Proyecto, Rubro, Año, Estado), tres bloques («Situación», «Qué hicimos» y «Resultado»), etiquetas de tecnología y un enlace.
- Si no hay resultado medible verificado, el bloque «Resultado» no se muestra. **Nunca se inventan cifras.**

### 6.10 Situación (problemas)

Ítem de lista con una cita en Source Serif itálica de `--t-entrada` (la situación tal como la diría el cliente) y, debajo, un enlace al servicio que la resuelve. Se dibuja una línea vertical de 1 px `--linea-fuerte` a la izquierda. Sin íconos.

### 6.11 Pregunta frecuente

`<details>` y `<summary>`. El indicador es una cruz de 12 px dibujada con dos líneas que rota 45° al abrir (0 ms con movimiento reducido). Borde inferior de 1 px `--linea`. Se marca con `FAQPage` en JSON-LD (BSK-060).

### 6.12 Formulario

- Etiqueta siempre visible encima del campo (Archivo 500, `--t-chico`) y ayuda debajo (`--tinta-3`).
- Campo de 48 px de alto, borde de 1 px `--tinta-2`, fondo `--fondo` y radio 0. Foco: `outline: 2px solid var(--foco); outline-offset: 2px`.
- Error: borde `--senal-error`, mensaje con ícono `alerta` y texto, enlazado con `aria-describedby`, y resumen de errores al inicio del formulario con foco programático.
- Opciones únicas («¿Qué necesitas?»): **casillas segmentadas**. Son radios nativos visualmente ocultos, cada uno con su caja de 1 px; la caja seleccionada va con fondo `--tinta` y texto `--fondo`.
- Casilla de consentimiento nativa con `accent-color: var(--acento)`.
- El botón de envío es `boton--primario` a todo el ancho en móvil.

### 6.13 Aviso (mensajes de Django)

Barra con borde izquierdo de 4 px del color de señal, fondo `--fondo-alterno`, ícono y texto. Usa `role="status"` para éxito e información y `role="alert"` para errores.

### 6.14 Cabecera

- Fondo sólido `--fondo` y regla inferior de 1 px `--linea-fuerte`. **Sin vidrio, sin desenfoque y sin cambio al hacer scroll.** Es `position: sticky` solo en escritorio (≥1024 px).
- Logotipo (32 px de alto), navegación con Archivo 500 `--t-chico` y CTA `boton--primario` compacto (40 px de alto) con el texto «Agenda un diagnóstico».
- La página activa se marca con un subrayado de 2 px `--acento` y `aria-current="page"`.
- Móvil: `<details>` con el `<summary>` «Menú» y un ícono de tres líneas desiguales (24/16/20 px). El panel ocupa todo el ancho bajo la cabecera y cierra con Escape (mismo comportamiento que el .cl actual).
- Selector de tema de 3 estados (Sistema, Claro y Oscuro) como grupo de botones con `aria-pressed`.

### 6.15 Pie

Cajetín grande en 4 columnas: (1) logotipo y frase, (2) navegación, (3) servicios, (4) contacto y legal. Línea final en Plex Mono: `© 2026 BLANDSKRON SpA · Santiago de Chile · Fundada por Bastián Landskron · blandskron.com`.

## 7. Iconografía

Sprite SVG propio en `web/static/icons/sprite.svg`. Retícula de 20 px, trazo de 1,5 px, extremos rectos (`stroke-linecap: square`), sin rellenos y con `currentColor`.

Íconos permitidos (no hay más sin actualizar este documento): `flecha-der`, `flecha-abajo`, `externo`, `correo`, `whatsapp` (glifo oficial de Meta, archivo aparte, ver `public/brand/whatsapp-glyph.svg`), `menu`, `cerrar`, `mas`, `alerta`, `ok`, `sol`, `luna`, `monitor`, `descargar`.

Se usan con `<svg class="icono" aria-hidden="true"><use href="{% static 'icons/sprite.svg' %}#flecha-der"/></svg>`.

## 8. Imágenes y diagramas

- **Fotografía** (si D-08 la entrega): personas reales trabajando y espacios reales. Tratamiento: escala de grises con la curva levantada y sin filtros de color. Formato AVIF o WebP con `srcset`, `width` y `height` explícitos y `loading="lazy"` excepto en el hero.
- **Sin** imágenes de stock, renders 3D, ilustraciones isométricas, imágenes generadas por IA ni capturas falsas de interfaces.
- **Diagramas**: HTML y CSS o SVG inline con trazo de 1,5 px `--tinta`, cotas en `--acento-deco` y textos en Plex Mono. Con `role="img"` y `aria-label` descriptivo.
- **Capturas de productos propios** (Kron): permitidas, dentro de un marco con borde de 1 px y leyenda numerada («Fig. 3 · Tablero de KronFlow»).

## 9. Lista de prohibiciones (verificación anti-IA)

Una plantilla que incluya cualquiera de estos elementos no pasa revisión (BSK-072):

- [ ] Degradados (`linear-gradient`, `radial-gradient` y `conic-gradient`) en fondos, bordes o texto.
- [ ] `backdrop-filter`, `filter: blur`, `drop-shadow`, `box-shadow` decorativo o brillos (*glow*).
- [ ] Cualquier violeta o morado (#8B5CF6, #7C3AED, #4A148C y similares).
- [ ] Insignias tipo píldora (`border-radius` ≥ 999px) y puntos pulsantes.
- [ ] Rejillas *bento* con tarjetas de distintos tamaños.
- [ ] Órbitas, constelaciones, nodos conectados de adorno o fondos de cuadrícula o puntos.
- [ ] Terminales o fragmentos de código falsos como decoración.
- [ ] Rótulos en inglés o en mayúsculas espaciadas («ENGINEERING CORE»).
- [ ] Texto con degradado o con un color distinto para «la palabra importante» del titular.
- [ ] Flechas Unicode (↗ → ↓) y emojis.
- [ ] Animaciones de aparición al hacer scroll, contadores animados, marquesinas o carruseles.
- [ ] Testimonios, logos de clientes o métricas sin respaldo del dueño.
- [ ] Héroes centrados con dos botones y un subtítulo debajo.
- [ ] Tres tarjetas iguales con ícono, título y párrafo en fila.
- [ ] Expresiones de la lista negra de [02-marca.md §3.1](02-marca.md#31-lista-negra-de-expresiones-no-usar-en-el-cl).

## 10. Estructura de archivos CSS y JS

```
web/static/
  css/
    tokens.css       # §2, §3.1, §4.1, §5: solo custom properties y @font-face
    base.css         # reset moderno, tipografía, retícula (.contenedor, .hoja), foco, utilidades (.sr-only)
    components.css   # §6, un bloque por componente, en el orden de este documento
    pages.css        # ajustes por plantilla (.pagina-inicio, .pagina-servicio), lo mínimo
  js/
    theme.js         # se carga en <head>, sin defer: aplica data-theme antes de pintar (≤1 KB)
    menu.js          # module: Escape, foco y cierre al navegar del <details> móvil (≤2 KB)
    form.js          # module: foco en el resumen de errores y bloqueo de doble envío (≤2 KB)
  fonts/  icons/  brand/  img/
```

- Se usa `@layer tokens, base, components, pages;` y anidación CSS nativa.
- Presupuesto: CSS total ≤ 40 KB sin comprimir y JS total ≤ 6 KB. Sin dependencias de terceros.
- Orden de carga en `<head>`: `theme.js` en línea o síncrono, precarga de 2 fuentes y los 4 CSS.
- Clases en español y BEM: `.bloque__elemento--modificador`. Nada de utilidades estilo Tailwind.

## 11. Página de referencia

Ruta `/_cota/`, disponible solo con `DEBUG=True` (BSK-016). Muestra cada token y componente en ambos temas. Es la fuente de verdad visual para revisar las tareas.
