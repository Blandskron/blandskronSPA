# Roadmap · Secciones especiales KronCode y BEAIF

Plan de trabajo por ciclos para mejorar `/kroncode`, unificar la política de enlaces del sitio, publicar la dirección de la empresa y crear la sección **BLANDSKRON Enterprise AI Framework (BEAIF)** con documentos base descargables.

Este archivo es el tablero oficial. Cualquier agente debe leerlo completo antes de tomar una tarjeta y respetar [AGENTS.md](../../AGENTS.md), la [Skill de diseño](../../.agents/skills/blandskron-cl-v2/SKILL.md), la [matriz de accesibilidad](accesibilidad.md) y el [contrato de KronDesignSystem](kron.md).

- Creado: 13 de diciembre de 2026, sobre `develop` en `a8cb0f3`.
- Alcance: `web/templates/products/`, `web/static/css/products.css`, plantillas compartidas de enlaces, `config/context_processors.py`, `apps/core/seo.py`, nueva app `apps/beaif/`, `web/guias/` y `web/static/beaif/`.
- Fuera de alcance: despliegue, cPanel, DNS y producción. Requieren solicitud explícita del usuario (regla firme 2 de AGENTS.md).

---

## 1. Tablero kanban

Reglas del tablero:

1. Toma solo tarjetas de **Por hacer** cuyas dependencias estén en **Terminado**.
2. Al empezar, mueve la tarjeta a **En progreso** y anota rama y fecha: `KC-02 · feature/kc-02-header · 2026-12-14`.
3. Al terminar, mueve la tarjeta a **Terminado** con el hash del commit y el número de PR. No marques una tarjeta terminada sin cumplir la sección 8 (definición de hecho).
4. Una tarjeta, una rama, un PR hacia `develop`. Si una tarjeta crece, divídela aquí antes de seguir (`BE-P1a`, `BE-P1b`).
5. Si te bloqueas, deja la tarjeta en **En progreso** con la línea `Bloqueo: <motivo>` y no avances tarjetas dependientes.

### Por hacer

| Ciclo | Tarjeta | Título | Depende de |
| --- | --- | --- | --- |
| 7 | D-06 | Decidir si se publica BEAIF en inglés y con qué alcance | — |

### En progreso

| Tarjeta | Rama | Inicio | Notas |
| --- | --- | --- | --- |
| — | — | — | — |

### Terminado

| Tarjeta | Commit | PR | Fecha |
| --- | --- | --- | --- |
| R-00 · Este roadmap | — | — | 2026-12-13 |
| D-01 | e8e8cc1 | #6 | 2026-12-13 |
| D-02 | e8e8cc1 | #6 | 2026-12-13 |
| D-03 | e8e8cc1 | #6 | 2026-12-13 |
| D-04 | e8e8cc1 | #6 | 2026-12-13 |
| LNK-01 | e8e8cc1 | #6 | 2026-12-13 |
| LNK-02 | e8e8cc1 | #6 | 2026-12-13 |
| DIR-01 | e8e8cc1 | #6 | 2026-12-13 |
| KC-01 | e8e8cc1 | #6 | 2026-12-13 |
| KC-02 | e8e8cc1 | #6 | 2026-12-13 |
| KC-03 | e8e8cc1 | #6 | 2026-12-13 |
| KC-04 | e8e8cc1 | #6 | 2026-12-13 |
| KC-05 | e8e8cc1 | #6 | 2026-12-13 |
| KC-06 | e8e8cc1 | #6 | 2026-12-13 |
| D-05 | ciclo 2 | ver historial | 2026-12-13 |
| BE-01 | ciclo 2 | ver historial | 2026-12-13 |
| BE-02 | ciclo 2 | ver historial | 2026-12-13 |
| BE-03 | ciclo 2 | ver historial | 2026-12-13 |
| BE-04 | ciclo 2 | ver historial | 2026-12-13 |
| BE-05 | ciclo 2 | ver historial | 2026-12-13 |
| BE-06 | ciclo 2 | ver historial | 2026-12-13 |
| BE-P1 | ciclo 3 | ver historial | 2026-12-13 |
| BE-P2 | ciclo 3 | ver historial | 2026-12-13 |
| BE-T1 | ciclo 3 | ver historial | 2026-12-13 |
| BE-P3 | ciclo 4 | ver historial | 2026-12-13 |
| BE-P4 | ciclo 4 | ver historial | 2026-12-13 |
| BE-T2 | ciclo 4 | ver historial | 2026-12-13 |
| BE-P5 | ciclo 5 | ver historial | 2026-12-13 |
| BE-P6 | ciclo 5 | ver historial | 2026-12-13 |
| BE-T3 | ciclo 5 | ver historial | 2026-12-13 |
| BE-P7 | ciclo 6 | ver historial | 2026-12-13 |
| BE-P8 | ciclo 6 | ver historial | 2026-12-13 |
| BE-T4 | ciclo 6 | ver historial | 2026-12-13 |
| BE-99 | ciclo 6 | ver historial | 2026-12-13 |

---

## 2. Diagnóstico de partida

### KronCode (`/kroncode` y `/en/kroncode`, 16 rutas)

Contenido en [kroncode.py](../apps/products/kroncode.py), vista en [views.py](../apps/products/views.py), plantillas [page.html](../templates/products/page.html) y [_kroncode.html](../templates/products/_kroncode.html), estilos en [products.css](../static/css/products.css).

| Hallazgo | Dónde | Tarjeta |
| --- | --- | --- |
| El header no tiene botón de tema ni navegación de secciones. | `page.html`, bloque `header` | KC-02 |
| El footer solo lista secciones: falta logo, derechos, legales, dirección y vuelta a blandskron.cl. | `page.html`, bloque `footer` | KC-03 |
| No usa el separador oficial `_separador.html`. | `_kroncode.html`, `page.html` | KC-04 |
| Todos los enlaces se subrayan (`text-decoration: underline`). | `products.css`, regla `.product-bar a, .product-actions a:not(.btn), .product-copy a` | KC-05 |
| Enlaces externos sin `target="_blank"`: GitHub, releases, archivos y tiendas. | `page.html` líneas de releases, stores y `links`; `_kroncode.html` `links.0` | LNK-02 |
| `theme.js` escribe etiquetas del botón en español también en `/en/`. | `static/js/theme.js`, `syncControls` | KC-01 |
| Los enlaces de privacidad y soporte se repiten en hero y pie. | `_kroncode.html` bloque `product-detail` | KC-06 |

### Sitio general

| Hallazgo | Dónde | Tarjeta |
| --- | --- | --- |
| Solo `_boton.html` y `_whatsapp.html` abren externos en pestaña nueva. Faltan: `_header.html` (Fundador), `_footer.html` (Fundador, WhatsApp), `_plataforma_card.html`, `contacto/_lista_contacto.html`, `contacto/gracias.html`. | plantillas listadas | LNK-02 |
| La dirección solo dice «Santiago, Chile». | `SITIO.ciudad`, `_footer.html`, `_lista_contacto.html`, `empresa.html`, `seo.py`, correos | DIR-01 |
| El tag `atributos_enlace_externo` existe y está probado, pero ninguna plantilla lo usa. | `apps/core/templatetags/core_links.py` | LNK-01 |

---

## 3. Normas que ninguna tarjeta puede romper

1. **CSP estricta:** cero `style="..."`, cero `on*="..."`, cero CDN. Todo script nuevo va en `static/js/` y se carga con `defer` o en `{% block scripts %}`.
2. **Tokens:** ningún `#hex` fuera de `tokens.css`. Estilos nuevos de KronCode y BEAIF en `@layer pages`. Componentes reutilizables nuevos en `@layer components` de `components.css`.
3. **Separador:** incluir siempre `{% include "components/_separador.html" %}`. No copiar ni modificar el SVG 17×31, sus gradientes ni su `aria-hidden`. Lo protegen `test_separador.py` y el contrato Kron.
4. **Marca:** Manrope, Inter, IBM Plex Mono, morado corporativo y profundo, logo desde `components/_logo.html`. No activar la raíz global de la alfa Kron.
5. **Contenido verificable:** prohibidos `[...]`, `PENDIENTE` y `POR CONFIRMAR` en plantillas y PDF (`PLACEHOLDER_RE` en `test_qa_rutas_y_consistencia.py`). En los documentos base, los campos para completar usan la clase `.campo` (tarjeta BE-04), nunca corchetes.
6. **Voz:** BLANDSKRON SpA en primera persona plural tuteando al lector. Eliminar del texto fuente toda frase dirigida al fundador («tu orientación profesional», «podrías publicarlo»).
7. **Marcas de terceros:** OpenAI, ISO, NIST y OWASP se citan como referencias con enlace oficial. Incluir siempre: «BEAIF es un marco independiente de BLANDSKRON SpA. No está afiliado ni respaldado por OpenAI, ISO, NIST ni otras organizaciones citadas. Usarlo no otorga certificaciones ni acredita cumplimiento normativo.»
8. **Accesibilidad:** WCAG 2.2 AA, un único `h1`, `lang` correcto, foco visible, sin desborde a 320 px, 0 violaciones *serious* o *critical* de axe en 5 anchos × 2 temas.
9. **Pruebas existentes:** `tests/e2e/test_products.py` exige exactamente un `footer a[href$='/privacy']` y uno `[href$='/support']`. Si el nuevo footer cambia eso, actualiza la prueba en la misma tarjeta y explica el motivo en el PR.

---

## 4. Tarjetas del ciclo 0 · Decisiones

Las decisiones las toma el usuario. El agente propone, registra la respuesta en esta sección y mueve la tarjeta.

### D-01 · Dirección comercial

- Dato recibido: «MORANDE 835 P 11 OF1107».
- Forma propuesta para publicar: **Morandé 835, piso 11, oficina 1107, Santiago, Chile**.
- Confirmar: tilde de Morandé, comuna (Santiago) y si se publica código postal. No inventar código postal.
- Decisión (13-12-2026, usuario): publicar «Morandé 835, piso 11, oficina 1107, Santiago, Chile», sin código postal.

### D-02 · Slug y nombre público

- Propuesta: ruta `/beaif/` con barra final, como el resto del sitio general. Título «BLANDSKRON Enterprise AI Framework», eyebrow «Liderazgo en IA · BEAIF».
- Evitar «AI Leadership» como nombre propio: es el nombre del curso de OpenAI Academy.
- Idioma inicial: solo español. Inglés en un ciclo posterior.
- Decisión (13-12-2026, usuario): se acepta la propuesta. Ruta `/beaif/`, solo español.

### D-03 · Formato editable

Un PDF reproduce el diseño de las guías, pero una organización no puede adaptarlo con facilidad.

- Recomendación: cada documento se publica en **PDF** (diseño de guías) y en **DOCX editable** generado desde la misma fuente. Los registros REG se publican en **XLSX** con una hoja de instrucciones.
- Implicancia: añadir `python-docx` y `openpyxl` solo a `requirements-dev.txt`. Los archivos generados se versionan en `static/beaif/`, igual que los PDF de guías. Producción no genera nada.
- Alternativa mínima: PDF más Markdown descargable, sin dependencias nuevas.
- Decisión (13-12-2026, usuario): PDF + DOCX por documento y XLSX para registros, generados en desarrollo.

### D-04 · Licencia

- Recomendación: Creative Commons Atribución 4.0 (CC BY 4.0) para los documentos, mencionada en portada, pie de cada PDF y página `/beaif/`.
- Sin licencia confirmada no se usa la expresión «open source».
- Decisión (13-12-2026, usuario): CC BY 4.0.

### D-05 · Fuentes verificadas

Antes de BE-02 y BE-05, comprobar en fuentes oficiales y registrar URL y fecha de consulta:

| Afirmación del texto fuente | Resultado (consulta 13-12-2026) | Fuente |
| --- | --- | --- |
| Curso AI Leadership de OpenAI Academy | Confirmado: ruta Lead AI Adoption; evaluar valor, conectar iniciativas con prioridades, definir responsables y gobernanza, y elaborar estrategia y hoja de ruta iniciales. | [OpenAI](https://openai.com/index/expanding-openai-academy-with-new-learning-paths/) |
| Entregable «AI Strategy Brief Pack» | **No confirmado.** Se elimina. TPL-003 se llama «Resumen ejecutivo de estrategia de IA». | — |
| Cinco principios Align, Activate, Amplify, Accelerate, Govern | Confirmados como nombres de la guía «Staying ahead in the age of AI». Las descripciones de BEAIF son propias, no citas. | [OpenAI](https://openai.com/business/guides-and-resources/staying-ahead-in-the-age-of-ai) |
| Programas AI Champion de OpenAI | Confirmado. | [OpenAI](https://openai.com/academy/champion-programs/) |
| ISO/IEC 42001, 23894, 27001, 27701 | Confirmadas. 42001 (2023) es un sistema de gestión de IA certificable por terceros; ISO no certifica. | [ISO 42001](https://www.iso.org/standard/42001) |
| NIST AI RMF: Govern, Map, Measure, Manage | Confirmado (NIST AI 100-1). NIST anuncia una revisión en curso. | [NIST](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) |
| OWASP GenAI Security Project | Confirmado, incluye Top 10 para aplicaciones agénticas. | [OWASP](https://genai.owasp.org/) |
| EU AI Act y RGPD | Reglamentos (UE) 2024/1689 y 2016/679. | [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) |
| Ley 21.719 | Publicada el 13-12-2024. La fecha de entrada en vigencia tiene versiones contradictorias: **no se publica una fecha**. | [BCN](https://www.bcn.cl/leychile/navegar?i=1209272) |

Si una afirmación no se confirma, se elimina o se reformula. No se publican iconos ni favicons de terceros copiados del texto fuente.

### D-06 · Versión en inglés (ciclo 7)

- Contexto: D-02 dejó BEAIF solo en español. Los 32 documentos, 20 plantillas y 15 registros están publicados desde el ciclo 6.
- Opciones: (a) solo las páginas de `/beaif/` en inglés, con descargas en español; (b) páginas y guía 00 en inglés; (c) traducción completa de documentos, plantillas y registros.
- Implicancia: (c) duplica las fuentes de `guias/beaif/` y los archivos de `static/beaif/`, y requiere revisar las referencias legales en cada idioma.
- Decisión: pendiente del usuario. Sin decisión no se abre el ciclo 7.

---

## 5. Tarjetas del ciclo 1 · KronCode, enlaces y dirección

### LNK-01 · Política única de enlaces

Objetivo: una sola forma de decidir `target` y `rel` en todo el sitio.

1. Regla: navegación interna (rutas relativas, `#ancla`, `blandskron.cl`, `mailto:`, `tel:`, archivos de `static/`) **sin** `target`. Navegación externa por HTTP(S) **con** `target="_blank" rel="noopener noreferrer"`.
2. Usar el tag existente `{% atributos_enlace_externo url %}` de [core_links.py](../apps/core/templatetags/core_links.py). Añadir al tag un texto oculto opcional para lectores de pantalla («se abre en una pestaña nueva» / «opens in a new tab» según `english`), o crear `components/_enlace.html` con parámetros `href`, `texto`, `clase`. Resuelto: filtro `es_externo` con aviso `sr-only` en plantillas generales, `_boton.html` y `especial/_enlace.html`. Documentado en la Skill.
3. Excepción documentada: los enlaces con atributo `download` son internos.
4. Prueba nueva en `apps/core/tests/test_enlaces.py`: recorre `RUTAS_HTML_PUBLICAS` y todas las rutas de `apps.products.catalog.pages()`, parsea cada `<a href>` y exige `target="_blank"` y `rel` con `noopener` si y solo si `es_url_externa(href)` es verdadero.

Aceptación: prueba en rojo antes de LNK-02 y en verde después. Skill actualizada con la regla (sin superar 120 líneas, lo verifica `test_docs_links.py`).

### LNK-02 · Aplicar la política

Archivos: `partials/_header.html`, `partials/_footer.html`, `components/_plataforma_card.html`, `contacto/_lista_contacto.html`, `contacto/gracias.html`, `products/page.html`, `products/_kroncode.html`. Revisar también enlaces externos en `apps/servicios/content.py` y `apps/products/kroncode.py` que lleguen a plantillas.

Aceptación: `test_enlaces.py` en verde. `partials/_whatsapp.html` y `_boton.html` siguen igual. Ningún enlace interno queda con `target`.

### DIR-01 · Dirección en el sitio general

1. En [context_processors.py](../config/context_processors.py) añadir a `SITIO` las claves `direccion` («Morandé 835, piso 11, oficina 1107») y `comuna` («Santiago»), según D-01. Mantener `ciudad`.
2. Mostrar la dirección completa en `_footer.html` (columna Contacto, dentro de `<address>`), `contacto/_lista_contacto.html` (fila Oficina), `core/empresa.html` y `legal/privacidad.html` (domicilio del responsable).
3. En [seo.py](../apps/core/seo.py) añadir `streetAddress` al `PostalAddress`. Ajustar la prueba de JSON-LD.
4. Correos `emails/acuse.*`: añadir la dirección si el contexto la recibe; si no, dejar fuera y anotarlo.

Aceptación: la dirección aparece en el pie de todas las páginas del sitio general, sin desborde a 320 px, y el JSON-LD valida.

### KC-01 · Layout especial compartido y botón de tema

Objetivo: KronCode y BEAIF comparten una familia visual propia, distinta del sitio general pero con los mismos tokens.

1. Crear `templates/especial/base.html` que extienda `base.html` y defina los bloques `header`, `footer` y `whatsapp` con parciales `especial/_header.html` y `especial/_footer.html`. Parámetros de contexto: `especial` (nombre, inicio, navegación, idioma alterno, enlaces legales, enlaces externos).
2. Extraer el botón de tema de `partials/_header.html` a `components/_tema.html`, con el mismo `id="theme-btn"` y las mismas clases. Reutilizarlo en ambos headers. Solo puede haber uno por página.
3. `theme.js`: leer las etiquetas desde `data-label-dark` y `data-label-light` del botón, con el español actual como respaldo. `components/_tema.html` las rellena en el idioma de la página.
4. Resuelto: header, footer y enlaces en `static/css/especial.css` (cargado por `especial/base.html`); `products.css` queda solo para el contenido de productos.

Aceptación: `/kroncode` renderiza igual que antes salvo el botón de tema. En `/en/kroncode` el botón dice «Switch to dark mode».

### KC-02 · Header especial

Contenido, de izquierda a derecha:

1. Logo con `components/_logo.html` enlazado a `/` (vuelta al sitio general).
2. Divisor vertical decorativo y nombre del producto en Manrope enlazado a su portada, con `aria-current="page"` en la portada.
3. Navegación de secciones en escritorio: Descargas, Documentación, Soporte, Seguridad. En móvil, un menú `<details>` o el patrón `menu-btn` existente, sin JavaScript nuevo si es posible.
4. Selector de idioma (`hreflang`, `lang`).
5. Botón de tema (`components/_tema.html`).
6. Botón primario «Descargar» con `components/_boton.html`.

Aceptación: header sticky opcional, una sola fila a 1024 px y 1440 px, sin desborde a 320 px, navegación por teclado completa, `aria-current` correcto en cada sección.

### KC-03 · Footer especial

Estructura inspirada en `.footer` del sitio general, con identidad de producto:

1. Fila superior: logo (`lazy=True`), descripción corta del producto y enlace «Volver a blandskron.cl».
2. Columnas: **Producto** (Descargas, Documentación, Historial), **Ayuda** (Soporte, Seguridad, GitHub Issues), **Legal** (Términos, Privacidad), **Empresa** (razón social, dirección en `<address>`, correo).
3. Fila inferior: «© {{ SITIO.anio }} BLANDSKRON SpA. Todos los derechos reservados.» y enlace a GitHub con `externo`.
4. Bilingüe con `english`.
5. Mantener exactamente un enlace a `/privacy` y uno a `/support` en el `footer` o actualizar `tests/e2e/test_products.py` (norma 9).

Aceptación: footer visible en las 16 rutas, contraste AA en ambos temas, sin subrayados.

### KC-04 · Separador oficial

Insertar `{% include "components/_separador.html" %}`:

- en la portada, entre el hero (`.product-stage`) y la grilla, y entre la grilla y `.product-detail`;
- en páginas interiores, después del `lead`;
- antes del footer especial.

Aceptación: `test_separador.py` sin cambios y en verde. El separador no recibe estilos nuevos.

### KC-05 · Enlaces sin subrayado

1. Quitar `text-decoration: underline` de `products.css`.
2. Nuevo patrón `.especial-link` en `@layer pages`: texto `--accent-text`, peso 650, icono `flecha-der` para internos y `externo` para externos desde `sprite.svg`, borde inferior transparente que pasa a `--accent` en `:hover` y `:focus-visible`.
3. En grupos de acciones, usar estilo chip: borde `--line`, radio `--r-sm`, relleno, fondo `--accent-soft` en hover.
4. Si un enlace queda dentro de un párrafo, debe tener un indicador no cromático (icono o peso). axe evalúa `link-in-text-block`.

Aceptación: ningún `a` de KronCode con `text-decoration` visible. Foco visible. Contraste 3:1 entre enlace y texto vecino.

### KC-06 · Revisión integral de las ocho secciones

Recorrer portada, `download`, `docs`, `support`, `security`, `changelog`, `terms` y `privacy` en ambos idiomas:

- quitar duplicados de privacidad y soporte en la portada si el footer ya los cubre;
- usar el patrón de bloques con eyebrow numerado de la portada también en páginas interiores;
- revisar que la dirección de BLANDSKRON SpA figure en `terms` y `privacy` como domicilio del responsable;
- regenerar capturas con `PRODUCT_SCREENSHOTS=1` y actualizar [README de KronCode](kroncode/README.md).

---

## 6. Tarjetas del ciclo 2 · Base de BEAIF

### BE-01 · App y contenido estructurado

1. Crear `apps/beaif/` con `apps.py`, `content.py`, `urls.py`, `views.py` y `tests/`. Registrar en `INSTALLED_APPS` y en `config/urls.py`.
2. `content.py` con dataclasses inmutables, como [servicios/content.py](../apps/servicios/content.py):
   - `Pilar(numero, slug, titulo, proposito, responsables, documentos)`
   - `Documento(codigo, slug, titulo, temas, ciclo)`
   - `Plantilla(codigo, titulo, finalidad, ciclo)`
   - `Registro(codigo, titulo, ciclo)`
   - `Principio(nombre, traduccion, descripcion, pilares)`
   - `Paso(numero, titulo, descripcion)` para el ciclo de 10 pasos
3. Cargar el contenido íntegro del texto fuente (8 pilares, 32 documentos, 20 plantillas, 15 registros, 10 pasos, 20 secciones de estructura, 14 referencias), corregido según la norma 6.
4. Prueba de consistencia: 8 pilares, 4 documentos por pilar, códigos AI-001 a AI-032 únicos y correlativos, TPL-001 a TPL-020, REG-001 a REG-015, total 67.

Rutas propuestas (sujetas a D-02):

| Ruta | Contenido |
| --- | --- |
| `/beaif/` | Portada |
| `/beaif/pilares/<slug>/` | Uno por pilar (8) |
| `/beaif/plantillas/` | 20 plantillas |
| `/beaif/registros/` | 15 registros |
| `/beaif/ciclo/` | Ciclo de implementación y orden de construcción |
| `/beaif/estructura/` | Estructura estándar de 20 secciones |
| `/beaif/referencias/` | Estándares complementarios, nota de fuentes y aviso de independencia |

### BE-02 · Portada

Bloques en orden, separados con `_separador.html`:

1. Hero: eyebrow, `h1`, bajada «Marco integral para la estrategia, gobernanza, implementación, adopción y mejora continua de la IA en las organizaciones», botones «Descargar guía del framework» y «Ver pilares».
2. Por qué un marco agnóstico: la lista de ocho dimensiones de independencia.
3. Ocho pilares en grilla con número, título, propósito y enlace a su página.
4. Relación con los cinco principios verificados en D-05.
5. Ciclo de 10 pasos.
6. El framework en cifras: 8 pilares, 32 documentos, 20 plantillas, 15 registros, 67 instrumentos. Son conteos del propio catálogo, no métricas de resultados.
7. Diez principios de BEAIF.
8. Aviso de independencia (norma 7) y licencia (D-04).
9. Banda de contacto con `/contacto/?necesidad=consultoria`.

### BE-03 · Páginas interiores

- Pilar: propósito, responsables, tabla de 4 documentos con temas, plantillas y registros relacionados (mapa de ciclos de la sección 7), y botones de descarga de BE-06.
- Plantillas y registros: tablas con código, título, finalidad, ciclo y descarga.
- Navegación anterior y siguiente entre pilares.
- Cada página incluye `structured_data` y canonical.

### BE-04 · Generador de documentos base

Extender [generar.py](../guias/generar.py) sin alterar las tres guías actuales:

1. Convertir `GUIAS` en colecciones: `guias` (salida `static/guias/`) y `beaif` (fuentes en `guias/beaif/`, salida `static/beaif/`).
2. Nueva plantilla `guias/beaif/base.html` basada en `guias/base.html`, con el mismo `tokens.css`, `guia.css`, logo, separador, cabecera, pie y folio. Cambios:
   - portada con código (`AI-001`), pilar, versión «Documento base 1.0», licencia y «Edición <mes> <año>»;
   - hoja 2 fija: «Cómo adaptar este documento» y tabla de control de versiones con filas vacías de clase `.campo`;
   - banda final con «Te ayudamos a adaptarlo a tu organización» y enlace a `/contacto/?necesidad=consultoria`.
3. Añadir a `guia.css` solo las clases nuevas: `.campo` (línea para completar con etiqueta, sin corchetes), `.ficha` (tabla de identificación) y `.control` (control de versiones). Sin colores hexadecimales.
4. Si D-03 elige DOCX, añadir `guias/exportar_docx.py`, que lee la misma fuente HTML y produce un DOCX con estilos Manrope/Inter, colores tomados de los tokens por nombre y la misma estructura de secciones.
5. Regenerar las tres guías existentes y verificar que sus PDF no cambian de páginas ni de texto (comparar con `pypdf` o `pdftotext`).

Aceptación: `python guias/generar.py` termina con código 0 y sin desbordes. Fuente y PDF se versionan juntos.

Implementado así (ciclo 2):

- `python guias/generar.py [guias|beaif]` genera una colección o, sin argumentos, ambas. Las tres guías conservan páginas y texto idénticos.
- Cada fuente `guias/beaif/<archivo_base>.html` es una plantilla Django que recibe las constantes de `apps/beaif/content.py`, `item` y `doc`. Escribe el contenido a partir de `content.py`, no copies títulos ni temas a mano.
- La hoja «Cómo adaptar este documento» vive en `guias/beaif/_adaptar.html` y el generador la inserta como primera hoja en todos los documentos base, salvo en BEAIF-000.
- El DOCX se exporta de las mismas hojas con `guias/exportar_docx.py` (python-docx, fijado en `requirements-dev.txt`).

### BE-05 · Documento 00, guía del framework

PDF `BEAIF-000-guia-del-framework.pdf`: resumen de pilares, cómo usar el catálogo, ciclo, orden de construcción, estructura estándar, referencias y aviso de independencia. Es la descarga principal de la portada.

### BE-06 · Descargas condicionadas

- Cada `Documento`, `Plantilla` y `Registro` calcula su archivo esperado en `static/beaif/`.
- La plantilla muestra el botón de descarga solo si el archivo existe (consultado al cargar la app, no por visita). Si no existe, se muestran los temas del documento sin botón ni texto de marcador.
- Enlaces con atributo `download` y nombre de archivo, como `_insights.html`.
- Prueba: todo archivo referenciado existe y todo archivo en `static/beaif/` está referenciado.

Así el sitio puede publicarse desde el ciclo 2 e ir sumando descargas por ciclo.

---

## 7. Tarjetas de los ciclos 3 a 6 · Documentos

Cada tarjeta BE-Pn produce 4 documentos. Cada tarjeta BE-Tn produce las plantillas y registros de su ciclo.

### Contrato de cada documento AI-0xx

1. Fuente en `guias/beaif/ai-0xx-<slug>.html`, hojas separadas con `<!-- hoja -->`, usando solo las clases de las guías (`entrada`, `tarjetas`, `tarjeta`, `subtitulo`, `lista`, `pasos`, `nota`, `medir`, `fuentes`, `table`) más las de BE-04.
2. Secciones obligatorias según la estructura estándar: identificación, control de versiones, resumen ejecutivo, propósito, objetivos, alcance, definiciones, principios, roles y responsabilidades, desarrollo, controles, indicadores de cumplimiento, riesgos, excepciones, documentos relacionados, referencias, frecuencia de revisión y aprobaciones. Las secciones que no aplican se fusionan y se explica por qué en la hoja 2.
3. El desarrollo cubre **todos** los temas listados para el documento en `content.py`.
4. Texto agnóstico: sin proveedores, modelos ni industrias particulares salvo como ejemplos marcados con «Ejemplo».
5. Sin cifras inventadas. Los indicadores se proponen como fórmula y línea base a medir por la organización.
6. Referencias con URL oficial verificadas en D-05.
7. Campos para completar con `.campo`: nombre de la organización, responsable, fecha de aprobación, versión, próxima revisión.
8. Extensión orientativa: 6 a 12 hojas.

Implementado así (ciclo 3):

- Las hojas de cierre son comunes: `{% include "beaif/_cierre.html" with aprueba=... rel="AI-00x TPL-0xx REG-0xx" refs="<nombres exactos de REFERENCIAS separados por |>" revision=... %}`. Opcional: `sin_excepcion`. Produce «Excepciones y documentos relacionados» y «Revisión y aprobación».
- Estructura usada en AI-001 a AI-008: resumen ejecutivo (propósito, alcance, objetivos); definiciones, principios y roles; dos a cuatro hojas de desarrollo que cubren todos los temas; controles, indicadores (fórmula y línea base) y riesgos; cierre común.
- `python guias/generar.py beaif AI-009 TPL-006` regenera solo esos códigos.
- Antes de citar un documento por código, comprueba su título en `content.py`: AI-014 es selección tecnológica, AI-015 desarrollo, AI-016 agentes, AI-020 operación y monitoreo, AI-029 auditoría. `test_codigos_citados_existen` solo verifica que el código exista.

### Contrato de plantillas y registros

- Plantilla TPL: 1 a 4 hojas, campos `.campo`, instrucciones breves por bloque y referencia al documento AI que la origina.
- Plantilla TPL implementada (ciclo 3): primera hoja `{% include "beaif/_ficha.html" with origen=... %}` (uso e identificación) y última con `{% include "beaif/_firmas.html" %}`. No llevan la hoja «Cómo adaptar».
- Registro REG implementado (ciclo 3): columnas, propósito, responsable y uso en `guias/registros_beaif.py`; `guias/exportar_xlsx.py` (openpyxl) produce el XLSX. Opciones de lista sin comas.
- Registro REG: según D-03, XLSX con hoja «Instrucciones» y hoja de datos con columnas definidas, validaciones de lista y sin datos de ejemplo reales. Alternativa: PDF de una hoja con la definición de columnas.

### Mapa de ciclos

| Ciclo | Tarjetas | Documentos | Plantillas | Registros |
| --- | --- | --- | --- | --- |
| 3 · Fundamentos organizacionales | BE-P1, BE-P2, BE-T1 | AI-001 a AI-008 | TPL-002, TPL-003, TPL-004, TPL-005, TPL-019 | REG-005, REG-009, REG-013, REG-015 |
| 4 · Fundamentos tecnológicos | BE-P3, BE-P4, BE-T2 | AI-009 a AI-016 | TPL-006, TPL-007, TPL-008, TPL-014 | REG-001, REG-002, REG-003, REG-004, REG-006, REG-008 |
| 5 · Implementación y adopción | BE-P5, BE-P6, BE-T3 | AI-017 a AI-024 | TPL-001, TPL-009, TPL-010, TPL-011, TPL-012, TPL-013, TPL-015 | REG-007, REG-010 |
| 6 · Consolidación y escalamiento | BE-P7, BE-P8, BE-T4 | AI-025 a AI-032 | TPL-016, TPL-017, TPL-018, TPL-020 | REG-011, REG-012, REG-014 |
| Total | | 32 | 20 | 15 |

### BE-99 · Cierre

Terminada en el ciclo 6. Sitemap, `llms.txt`, enlace en el footer general y `RUTAS_HTML_PUBLICAS` usan `apps.beaif.content.rutas()` desde el ciclo 2. Todas las páginas BEAIF llevan JSON-LD de migas. El cierre agregó la tarjeta BEAIF en `_insights.html`, las capturas y el [README de mantenimiento](beaif/README.md), y la prueba `test_framework_completo_publicado`.

- `sitemap.xml`, `llms.txt` y JSON-LD con todas las rutas BEAIF.
- Enlace a BEAIF en el footer general (columna Empresa) y tarjeta en `_insights.html` con la guía 00.
- Capturas en `docs/beaif/` y README de mantenimiento: cómo añadir un documento, regenerar y publicar.
- Evaluar versión en inglés como nuevo ciclo: queda como decisión D-06 del ciclo 7.

---

## 8. Definición de hecho por tarjeta

Desde `web/`, con las variables de CI:

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py -m ruff check .
& $py -m ruff format --check .
& $py manage.py check --deploy
& $py manage.py makemigrations --check --dry-run
& $py manage.py collectstatic --noinput
& $py -m pytest apps
& $py -m pytest tests/e2e
```

Además, según la tarjeta:

- Tarjetas con PDF: `& $py guias/generar.py` sin desbordes y fuente más PDF en el mismo commit.
- Tarjetas visuales: revisar `/_cota/` y las rutas afectadas con `?tema=light` y `?tema=dark` a 320, 768 y 1440 px.
- Tarjetas con rutas nuevas: añadirlas a `RUTAS_HTML_PUBLICAS` y a una prueba e2e equivalente a `tests/e2e/test_products.py`.
- Commit en español con el tráiler `Co-authored-by` del agente. PR hacia `develop` con los dos controles de CI en verde.
- Actualizar este tablero en el mismo PR.
