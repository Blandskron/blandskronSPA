# Etapa 1 · Fichas de tareas SEO-E1

Fichas ejecutables, una por agente y PR. Antes de tomar una ficha, lee el [plan maestro](README.md): reglas, decisiones, matriz de trazabilidad y Quality Gates QG-1 a QG-6.

Cómo usarlas:

- **Estados:** `Pendiente`, `Bloqueada (D-E1-xx)`, `En progreso · rama · fecha`, `Terminada · commit · PR`. Al cambiar de estado, actualiza esta tabla y la ficha en el mismo PR.
- **Prioridad:** P0 bloquea la etapa. P1 es necesaria para el cierre. P2 conviene si alcanza el tiempo. P3 es opcional y puede pasar a la etapa 2.
- **Rutas:** las rutas de archivos son relativas a `web/`.
- **Gates:** «QG comunes» significa QG-1 a QG-6.

| ID | Tarea | Prioridad | Estado | Fecha objetivo |
| --- | --- | --- | --- | --- |
| SEO-E1-001 | Decisiones de negocio y alcance | P0 | En progreso · docs/seo-e1-001-decisiones · 13-12-2026. Faltan D-E1-02, 03 y 04 | 15-12-2026 |
| SEO-E1-002 | Línea base técnica | P0 | Terminada · e9f75a2 · PR #20 | 15-12-2026 |
| SEO-E1-003 | Search Console y Bing Webmaster Tools | P0 | Pendiente (usuario) | 16-12-2026 |
| SEO-E1-004 | HTTPS obligatorio, HSTS y despliegue pendiente | P0 | Pendiente (usuario) | 16-12-2026 |
| SEO-E1-005 | Mapa de palabras clave y línea base competitiva | P0 | Terminada · develop, sin PR · 15-12-2026 | 17-12-2026 |
| SEO-E1-006 | Decisión de renderizado e indexabilidad sin JS | P1 | Terminada · 64b8a8a · PR #19 | 15-12-2026 |
| SEO-E1-007 | Sitemap con `lastmod` y `hreflang` | P1 | Pendiente | 17-12-2026 |
| SEO-E1-008 | Política explícita de crawlers | P1 | Pendiente | 17-12-2026 |
| SEO-E1-009 | Metadatos y Open Graph por URL | P1 | Pendiente | 19-12-2026 |
| SEO-E1-010 | JSON-LD de entidades | P1 | Pendiente | 26-12-2026 |
| SEO-E1-011 | Canonical, parámetros y duplicados | P0 | Pendiente | 17-12-2026 |
| SEO-E1-012 | Rendimiento y Core Web Vitals | P1 | Pendiente | 27-12-2026 |
| SEO-E1-013 | Cabeceras de seguridad | P1 | Pendiente | 18-12-2026 |
| SEO-E1-014 | Propuesta de valor, H1 y títulos | P0 | Pendiente | 19-12-2026 |
| SEO-E1-015 | Arquitectura de información y navegación | P0 | Bloqueada (014) | 21-12-2026 |
| SEO-E1-016 | Componentes del sistema de diseño | P1 | Bloqueada (014) | 21-12-2026 |
| SEO-E1-017 | Conversión comercial | P1 | Bloqueada (015) | 23-12-2026 |
| SEO-E1-018 | Accesibilidad y responsive de lo nuevo | P1 | Bloqueada (016) | 22-12-2026 |
| SEO-E1-019 | Modelo de contenido de servicios v2 | P0 | Bloqueada (016) | 22-12-2026 |
| SEO-E1-020 | Enriquecer los 8 servicios existentes | P0 | Bloqueada (019) | 24-12-2026 |
| SEO-E1-021 | Páginas de servicios nuevos confirmados | P1 | Bloqueada (020) | 26-12-2026 |
| SEO-E1-022 | Enlazado interno temático | P0 | Bloqueada (021) | 28-12-2026 |
| SEO-E1-023 | Verificación de fuentes de proyectos | P1 | Pendiente | 20-12-2026 |
| SEO-E1-024 | Hub del ecosistema y páginas por proyecto | P1 | Bloqueada (023) | 27-12-2026 |
| SEO-E1-025 | Repositorios y perfiles técnicos | P2 | Pendiente (usuario) | 27-12-2026 |
| SEO-E1-026 | Empresa: historia, misión, visión y metodología | P1 | Bloqueada (D-E1-02) | 23-12-2026 |
| SEO-E1-027 | Fundador y colaboradores | P1 | Bloqueada (D-E1-03) | 25-12-2026 |
| SEO-E1-028 | Certificaciones y participaciones verificables | P1 | Bloqueada (D-E1-04) | 26-12-2026 |
| SEO-E1-029 | Casos y portafolio | P2 | Pendiente | 26-12-2026 |
| SEO-E1-030 | Confianza legal y coherencia NAP | P1 | Pendiente | 26-12-2026 |
| SEO-E1-031 | Arquitectura del Knowledge Hub | P1 | Bloqueada (016) | 24-12-2026 |
| SEO-E1-032 | Guías PDF a HTML indexable | P1 | Bloqueada (031) | 26-12-2026 |
| SEO-E1-033 | Guía 00 de BEAIF en HTML | P2 | Bloqueada (032) | 27-12-2026 |
| SEO-E1-034 | Artículos originales iniciales | P3 | Bloqueada (033) | 29-12-2026 |
| SEO-E1-035 | Medición y conversiones | P1 | Bloqueada (003, 017) | 24-12-2026 |
| SEO-E1-036 | Visibilidad en motores generativos | P1 | En progreso · develop · 15-12-2026. ChatGPT y Gemini medidos; faltan Perplexity, Copilot y Claude (requieren sesión) | 18-12-2026 |
| SEO-E1-037 | Directorios y backlinks legítimos | P2 | Bloqueada (024, 030) | 30-12-2026 |
| SEO-E1-038 | Revisión integral de preparación para producción | P0 | Bloqueada (todas las P0 y P1) | 31-12-2026 |

---

## C0 · Decisiones y línea base

### SEO-E1-001 · Decisiones de negocio y alcance

- **Objetivo:** resolver D-E1-01 a D-E1-08 con datos reales antes de escribir contenido.
- **Contexto:** la regla de contenido verificable impide crear servicios, perfiles o certificaciones sin confirmación.
- **Prioridad:** P0.
- **Alcance:** el agente presenta cada pregunta con una propuesta. El usuario responde y adjunta evidencia (URL, repositorio o documento). El agente registra cada decisión en la sección 7 del plan con su fecha.
- **Dependencias:** ninguna.
- **Archivos:** `docs/etapa-1/README.md`.
- **Requisitos:** no se completa nada por suposición.
- **Aceptación:** D-E1-01 a D-E1-08 tienen decisión o «fuera de la etapa».
- **Pruebas:** `test_docs_links` en verde.
- **Gates:** QG-4 y QG-6.
- **Evidencias:** el diff de la tabla de decisiones.
- **Riesgos y reversión:** si la decisión llega tarde, se recorta el alcance de 021 y 027. Reversión: no aplica.
- **Estado:** En progreso desde el 13-12-2026. Decididas D-E1-01, 05, 06, 07 y 08. Faltan D-E1-02, 03 y 04, que bloquean 026 a 028 pero no la ruta crítica. Fecha objetivo: 15-12-2026.

### SEO-E1-002 · Línea base técnica

- **Objetivo:** medir el punto de partida antes de cambiar nada.
- **Contexto:** solo existe Lighthouse local de la portada. Producción no tiene medición.
- **Prioridad:** P0.
- **Alcance:**
  - Lighthouse móvil y escritorio, mediana de 3 ejecuciones, para estas plantillas: portada, servicios, detalle de servicio, tecnología, empresa, contacto, legal, KronCode, BEAIF portada, BEAIF pilar, BEAIF catálogo.
  - Inventario de URL rastreables (estado, canonical, título, H1, profundidad de clics y enlaces entrantes).
  - Peso por página y TTFB en frío y en caliente.
  - Datos de campo de Core Web Vitals (CrUX) si existen.
- **Dependencias:** ninguna. Repetir BEAIF después de 004.
- **Archivos:** `docs/etapa-1/linea-base.md` (nuevo) y un script reutilizable en `tests/e2e/` o `scripts/`, si hace falta.
- **Requisitos:** la versión de Lighthouse queda anotada. No se descartan ejecuciones malas: se informa la mediana y el rango.
- **Aceptación:** existe una tabla por plantilla con las 4 categorías, LCP, CLS, INP o TBT y TTFB, y las limitaciones están declaradas.
- **Pruebas:** manuales y reproducibles con los comandos documentados.
- **Gates:** QG-6.
- **Evidencias:** los JSON de Lighthouse resumidos, fecha y hora.
- **Riesgos y reversión:** la variabilidad de red se mitiga con 3 ejecuciones y anotando la hora. Reversión: no aplica.
- **Estado:** Terminada el 15-12-2026 en `e9f75a2`, integrada con el PR #20. Resultado en [linea-base.md](linea-base.md): las 13 plantillas cumplen la meta de O2 salvo accesibilidad 98 en el detalle de servicio (`heading-order`). CrUX sin dato hasta 003.

### SEO-E1-003 · Search Console y Bing Webmaster Tools

- **Objetivo:** tener datos reales de indexación, consultas y rendimiento en IA generativa.
- **Contexto:** Google exige que el sitio esté incluido en sus funciones generativas desde Search Console y ofrece un informe de rendimiento de IA generativa.
- **Prioridad:** P0.
- **Alcance:**
  - El usuario verifica la propiedad de dominio por DNS (recomendado) o con un meta tag configurable por variable de entorno (`SEARCH_VERIFICATION_*`), sin scripts.
  - Envía el sitemap y revisa la inclusión en las funciones generativas.
  - En Bing, importa desde Search Console.
- **Dependencias:** 004, para evitar que se indexen duplicados HTTP.
- **Archivos:** solo si se usa meta tag: `config/settings.py`, `templates/partials/_head.html` y `example.env`.
- **Requisitos:** no se guardan credenciales en git. El valor del meta tag es público, pero va en una variable de entorno.
- **Aceptación:** las dos propiedades están verificadas, el sitemap aparece «correcto» y la primera exportación de cobertura está guardada en la línea base.
- **Pruebas:** si se agrega el meta tag, una prueba de que solo aparece con la variable definida.
- **Gates:** QG-2 y QG-6.
- **Evidencias:** capturas de verificación y del sitemap procesado.
- **Riesgos y reversión:** verificar con la cuenta equivocada se corrige agregando un usuario propietario. Reversión: quitar el registro DNS o la variable.
- **Estado:** Pendiente (usuario), 16-12-2026.

### SEO-E1-004 · HTTPS obligatorio, HSTS y despliegue pendiente

- **Objetivo:** dejar una sola versión canónica en producción y publicar BEAIF.
- **Contexto:** `http://blandskron.cl/` responde 200 sin redirección ni HSTS, y `/beaif/` responde 404 porque falta el despliegue.
- **Prioridad:** P0.
- **Alcance:**
  - El usuario despliega `main`.
  - Revisa `DJANGO_SECURE_SSL_REDIRECT=true` y que LiteSpeed o cPanel no respondan HTTP antes que Django. Si fuera necesario, agrega una redirección en `.htaccess`.
  - Confirma que todos los subdominios funcionan con HTTPS antes de activar HSTS con subdominios.
  - Repite la lista de [despliegue.md](../despliegue.md).
- **Dependencias:** solicitud explícita del usuario (regla firme 2).
- **Archivos:** configuración de producción, fuera de git. `docs/despliegue.md` si cambia el procedimiento.
- **Requisitos:** el agente no toca producción. Solo prepara instrucciones.
- **Aceptación:** `curl -I http://blandskron.cl/x` → `301` a `https`. La respuesta HTTPS trae `Strict-Transport-Security`. `/beaif/`, `/en/beaif/` y las descargas responden 200.
- **Pruebas:** manuales con `curl` y en navegador privado.
- **Gates:** QG-2 y QG-6.
- **Evidencias:** salidas de `curl` con fecha.
- **Riesgos y reversión:** HSTS es difícil de revertir, así que se empieza con `max-age` corto (300), se verifica y después se sube. Reversión: volver al despliegue anterior y bajar `max-age`.
- **Estado:** Pendiente (usuario), 16-12-2026.

### SEO-E1-005 · Mapa de palabras clave y línea base competitiva

- **Objetivo:** asignar una intención principal y secundarias a cada URL y medir dónde estamos frente a competidores.
- **Contexto:** sin mapa hay riesgo de canibalización entre agentes, multiagente, MCP e IA empresarial.
- **Prioridad:** P0.
- **Alcance:**
  - Lista de términos candidatos para Chile y español. Ejemplos a validar: «agentes de IA para empresas», «desarrollo de software a medida Chile», «RAG empresas», «Model Context Protocol», «IA privada modelos locales», «automatización de procesos con IA», «gobernanza de IA», «consultoría de IA Chile», «capacitación en IA para empresas».
  - Se valida con Search Console, sugerencias del buscador y herramientas disponibles. No se inventan volúmenes: si no hay fuente, se marca «sin dato».
  - Matriz de URL → intención → término principal → términos secundarios → competidor que hoy ocupa el resultado.
  - Repetir la búsqueda de 42Labs, Forcast e «Inteligencia Artificial Chile».
- **Dependencias:** 001 (D-E1-01) y 002.
- **Archivos:** `docs/etapa-1/palabras-clave.md` (nuevo).
- **Requisitos:** un término principal pertenece a una sola URL. Los competidores se describen sin copiar sus textos.
- **Aceptación:** todas las URL indexables actuales y las previstas tienen fila. No hay términos principales duplicados.
- **Pruebas:** un script verifica que no se repitan términos principales en la matriz. Revisión manual.
- **Gates:** QG-4 y QG-6.
- **Evidencias:** la matriz, las fuentes y la fecha de consulta.
- **Riesgos y reversión:** sin herramientas de volumen, la priorización es cualitativa y se ajusta con los datos de Search Console. Reversión: no aplica.
- **Estado:** Terminada el 15-12-2026, directo en `develop` por pedido del usuario. Matriz de 96 URL (77 actuales y 19 previstas) en [palabras-clave.md](palabras-clave.md) y prueba `test_palabras_clave` en verde. Volúmenes sin dato hasta tener Search Console (003).

## C1 · SEO técnico

### SEO-E1-006 · Decisión de renderizado e indexabilidad sin JS

- **Objetivo:** documentar que el renderizado en servidor de Django cumple el requisito de SSR, SSG o prerendering, y blindarlo con pruebas.
- **Contexto:** el pedido exige evaluar SSR, SSG o prerendering. La arquitectura actual ya entrega HTML completo, así que agregar otro mecanismo sería complejidad sin beneficio (KISS).
- **Prioridad:** P1.
- **Alcance:**
  - Registro de decisión en el plan.
  - Prueba que, sin ejecutar JS, cada ruta pública contiene su H1, sus párrafos principales y sus enlaces.
  - Revisar que el rotador del hero y las pestañas de industrias muestren todo su contenido sin JS.
- **Dependencias:** ninguna.
- **Archivos:** `docs/etapa-1/README.md` y `apps/core/tests/`.
- **Requisitos:** no se agrega ningún framework.
- **Aceptación:** la prueba recorre `RUTAS_HTML_PUBLICAS` y verifica el contenido esencial en la respuesta del servidor.
- **Pruebas:** nueva `test_indexable_sin_js`.
- **Gates:** QG comunes.
- **Evidencias:** salida de la prueba.
- **Riesgos y reversión:** ninguno relevante. Reversión: revertir el PR.
- **Estado:** Terminada el 15-12-2026 en `64b8a8a`, integrada con el PR #19. Decisión DT-E1-01 registrada en la sección 7 del plan y prueba `test_indexable_sin_js` en verde (45 rutas públicas y 32 de productos).

### SEO-E1-007 · Sitemap con `lastmod` y `hreflang`

- **Objetivo:** ayudar al rastreo con fechas reales y pares de idioma.
- **Contexto:** el sitemap actual solo tiene `<loc>`.
- **Prioridad:** P1.
- **Alcance:**
  - `lastmod` desde una fecha de contenido mantenida en código. No se usa la fecha del despliegue.
  - `xhtml:link rel="alternate"` para los pares de KronCode y BEAIF.
  - Solo se listan URL 200 indexables.
  - Valorar un índice de sitemaps si se superan 50 000 URL. Hoy no hace falta.
- **Dependencias:** 006.
- **Archivos:** `apps/core/views.py` (`sitemap_xml`), `apps/beaif/content.py`, `apps/products/catalog.py` y pruebas.
- **Requisitos:** XML válido según el esquema de sitemaps. Las fechas no se inventan: si no hay fecha, no se publica `lastmod`.
- **Aceptación:** cada URL del sitemap responde 200 con un canonical igual a sí misma, y cada par ES/EN se declara en ambos sentidos.
- **Pruebas:** nueva `test_sitemap` y revisión en Search Console.
- **Gates:** QG comunes.
- **Evidencias:** extracto del XML y captura de Search Console.
- **Riesgos y reversión:** un `lastmod` incorrecto quita confianza a la señal, por eso solo se usan fechas reales. Reversión: revertir el PR.
- **Estado:** Pendiente, 17-12-2026.

### SEO-E1-008 · Política explícita de crawlers

- **Objetivo:** declarar en `robots.txt` la política para buscadores y crawlers de IA, y comprobar que el hosting no los bloquea.
- **Contexto:** hoy hay `User-agent: *` sin distinción y no se ha verificado el comportamiento de LiteSpeed o ModSecurity frente a esos bots.
- **Prioridad:** P1.
- **Alcance:**
  - Grupos explícitos según D-E1-05: Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, GPTBot, Claude-SearchBot, ClaudeBot, PerplexityBot, Google-Extended y Applebot-Extended.
  - Mantener `llms.txt` actualizado, sabiendo que Google lo ignora.
  - Probar con `curl -A` cada user-agent contra producción.
- **Dependencias:** 001 (D-E1-05) y 006.
- **Archivos:** `apps/core/views.py` (`robots_txt`, `llms_txt`) y pruebas.
- **Requisitos:** `SITE_NOINDEX` sigue bloqueando todo en staging.
- **Aceptación:** `robots.txt` refleja la decisión y producción responde 200 a cada user-agent.
- **Pruebas:** nueva `test_robots` y `curl` manual.
- **Gates:** QG comunes.
- **Evidencias:** tabla de user-agent con su respuesta.
- **Riesgos y reversión:** un bloqueo involuntario desindexa el sitio, por eso la prueba exige que Googlebot y Bingbot estén permitidos. Reversión: revertir el PR.
- **Estado:** Pendiente (D-E1-05: permitir todos), 17-12-2026.

### SEO-E1-009 · Metadatos y Open Graph por URL

- **Objetivo:** que cada URL tenga título, descripción e imagen social propios.
- **Contexto:** todas las páginas comparten `social.png`.
- **Prioridad:** P1.
- **Alcance:**
  - Títulos y descripciones de 005 aplicados en vistas y `content.py`.
  - Imágenes OG de 1200×630 por sección (servicios, ecosistema, BEAIF, KronCode, hub), generadas con el pipeline de Playwright de `guias/` y versionadas.
  - `og:locale:alternate` en las páginas bilingües.
- **Dependencias:** 005.
- **Archivos:** `apps/*/views.py`, `apps/*/content.py`, `templates/partials/_head.html`, `static/brand/og/` y `guias/`.
- **Requisitos:** títulos de 60 caracteres o menos y descripciones de 160 o menos, sin truncar el sentido. Sin hex fuera de tokens en las fuentes HTML de las imágenes.
- **Aceptación:** no hay títulos ni descripciones duplicados entre URL indexables, y cada sección tiene su imagen.
- **Pruebas:** nueva `test_metadatos_unicos` (incluye longitudes y unicidad) y depurador de Open Graph.
- **Gates:** QG comunes.
- **Evidencias:** tabla URL → título → descripción → imagen.
- **Riesgos y reversión:** cambiar un título puede bajar el CTR temporalmente, así que se registra la fecha para comparar en Search Console. Reversión: revertir el PR.
- **Estado:** Pendiente, 19-12-2026.

### SEO-E1-010 · JSON-LD de entidades

- **Objetivo:** conectar semánticamente BLANDSKRON, su fundador, sus servicios, sus proyectos y su conocimiento.
- **Contexto:** falta `Person`, `founder`, `sameAs` técnicos, `SoftwareSourceCode` y `Article`.
- **Prioridad:** P1.
- **Alcance:** grafo con `@id` estables:
  - `Organization` con `founder`, `sameAs` (GitHub, PyPI, blandskron.com y perfiles confirmados) y `contactPoint`;
  - `Person`;
  - `Service` con `provider`;
  - `SoftwareSourceCode` o `SoftwareApplication` por proyecto, con `license`, `codeRepository` y `softwareVersion`;
  - `CreativeWork` para BEAIF con `license` CC BY 4.0;
  - `Article` en el hub.
- **Dependencias:** 009, 020, 024, 027 y 031. Se completa incrementalmente.
- **Archivos:** `apps/core/seo.py`, vistas y pruebas.
- **Requisitos:** cada dato del JSON-LD aparece en el texto visible de la página. No se marcan reseñas ni valoraciones inexistentes.
- **Aceptación:** el validador de Schema.org no da errores, y la prueba de resultados enriquecidos tampoco en los tipos elegibles.
- **Pruebas:** nueva `test_schema` y validadores externos.
- **Gates:** QG comunes.
- **Evidencias:** capturas de los validadores por tipo.
- **Riesgos y reversión:** un marcado engañoso puede traer una acción manual, por eso se exige coincidencia con el texto visible. Reversión: revertir el PR.
- **Estado:** Pendiente, 26-12-2026.

### SEO-E1-011 · Canonical, parámetros y duplicados

- **Objetivo:** evitar contenido duplicado por protocolo, host, barra final o parámetros.
- **Contexto:**
  - `?necesidad=` en contacto y `?tema=` generan variantes.
  - KronCode usa rutas sin barra y el resto con barra, por decisión registrada.
- **Prioridad:** P0.
- **Alcance:**
  - El canonical ignora los parámetros no indexables.
  - Las variantes con o sin barra redirigen con `301` a la forma oficial.
  - Las páginas de error y de gracias son `noindex`.
  - Inventario de páginas de bajo valor, para decidirlas con el usuario. No se elimina nada.
- **Dependencias:** 004.
- **Archivos:** `config/security.py`, `templates/partials/_head.html`, vistas y pruebas.
- **Requisitos:** no se cambia ninguna URL publicada.
- **Aceptación:** en cada ruta, `?tema=dark`, `?necesidad=x` y `?utm_*` mantienen el canonical limpio, y la variante de barra responde 301.
- **Pruebas:** nueva `test_canonical_parametros` y `test_rutas_historicas` (RQ-14).
- **Gates:** QG comunes.
- **Evidencias:** salida de las pruebas y `curl` en producción.
- **Riesgos y reversión:** una redirección en bucle se detecta con una prueba de 1 salto máximo. Reversión: revertir el PR.
- **Estado:** Pendiente, 17-12-2026.

### SEO-E1-012 · Rendimiento y Core Web Vitals

- **Objetivo:** lograr Lighthouse ≥ 95/100/100/100 por plantilla en producción y Core Web Vitals en «bueno».
- **Contexto:** el TTFB de la portada fue de 1,55 s en frío, los estáticos tienen caché de 7 días sin hash y la portada tiene animaciones.
- **Prioridad:** P1.
- **Alcance:**
  - Nombres de estáticos con hash (`CompressedManifestStaticFilesStorage` de WhiteNoise) y caché larga inmutable.
  - Compresión br o gzip verificada en LiteSpeed.
  - Caché de vistas de contenido estático (`cache_page` con la caché de archivos existente).
  - Imágenes con `width`, `height`, `loading` y formatos modernos.
  - Revisión de preload de fuentes.
  - Presupuesto de peso por plantilla.
- **Dependencias:** 002 y las plantillas definitivas (020, 024 y 031).
- **Archivos:** `config/settings.py`, `apps/*/views.py`, `templates/`, `static/` y pruebas.
- **Requisitos:** no se ocultan contenidos ni se aplaza contenido esencial para mejorar el puntaje. La CSP se mantiene.
- **Aceptación:** mediana de 3 ejecuciones por plantilla en producción que cumpla el objetivo. Cualquier plantilla por debajo queda documentada con su causa y su plan.
- **Pruebas:** e2e sin desbordes, nueva prueba de presupuesto de peso y Lighthouse manual.
- **Gates:** QG comunes.
- **Evidencias:** tabla antes y después contra 002.
- **Riesgos y reversión:** una caché de vistas obsoleta tras desplegar se evita con una clave versionada por despliegue. Reversión: revertir el PR y vaciar la caché.
- **Estado:** Pendiente, 27-12-2026.

### SEO-E1-013 · Cabeceras de seguridad

- **Objetivo:** lograr 100 en buenas prácticas y una postura Security by Design visible.
- **Contexto:** la CSP es estricta, pero falta HSTS en producción y hay que revisar `Permissions-Policy`, `X-Content-Type-Options` y `Cross-Origin-Opener-Policy`.
- **Prioridad:** P1.
- **Alcance:**
  - Completar las cabeceras en `SecurityHeadersMiddleware`.
  - Confirmar el vencimiento de `security.txt`.
  - Analizar con un escáner público de cabeceras.
- **Dependencias:** 004 y 011.
- **Archivos:** `config/security.py` y pruebas de seguridad.
- **Requisitos:** no romper las descargas, el formulario ni el admin.
- **Aceptación:** todas las cabeceras están presentes en HTML y estáticos, y las pruebas e2e siguen en verde.
- **Pruebas:** ampliar las pruebas de seguridad existentes.
- **Gates:** QG comunes.
- **Evidencias:** el informe del escáner.
- **Riesgos y reversión:** una política demasiado estricta podría bloquear funciones, pero las pruebas e2e lo detectan. Reversión: revertir el PR.
- **Estado:** Pendiente, 18-12-2026.

## C2 · Identidad, arquitectura y UX

### SEO-E1-014 · Propuesta de valor, H1 y títulos

- **Objetivo:** expresar con claridad qué hace BLANDSKRON, para quién y con qué evidencia.
- **Contexto:** el H1 de la portada («Inteligencia artificial que funciona en el mundo real») no menciona el tipo de cliente ni el país.
- **Prioridad:** P0.
- **Alcance:**
  - Propuesta de valor para empresas: ingeniería de software e IA agéntica en Chile, con open source verificable.
  - H1, bajada y CTA de la portada, empresa e índices, según 005.
  - Se conservan todas las secciones de la portada.
- **Dependencias:** 005.
- **Archivos:** `templates/core/secciones/_hero.html`, `apps/core/views.py`, `apps/servicios/content.py` y `templates/core/empresa.html`.
- **Requisitos:** voz de primera persona plural, sin superlativos ni cifras sin fuente, y textos con extensión equivalente para no romper la maqueta.
- **Aceptación:** el usuario aprueba los textos en el PR y la prueba de metadatos queda en verde.
- **Pruebas:** `test_metadatos_unicos`, e2e y revisión editorial.
- **Gates:** QG comunes.
- **Evidencias:** capturas antes y después en claro y oscuro.
- **Riesgos y reversión:** perder términos que ya posicionan se mitiga revisando las consultas actuales en Search Console. Reversión: revertir el PR.
- **Estado:** Pendiente, 19-12-2026. 005 terminada.

### SEO-E1-015 · Arquitectura de información y navegación

- **Objetivo:** que el header, el footer y las migas lleven a las páginas que deben posicionar.
- **Contexto:** el header solo enlaza anclas de la portada.
- **Prioridad:** P0.
- **Alcance:**
  - Árbol de navegación: Servicios, Ecosistema, Conocimiento, BEAIF, Empresa y Contacto.
  - Cada entrada enlaza a una página real y conserva el acceso a las secciones de la portada.
  - Footer con mapa temático.
  - Menú móvil con el mismo árbol.
  - Se conserva el enlace al fundador.
- **Dependencias:** 014.
- **Archivos:** `templates/partials/_header.html`, `_footer.html`, `static/css/components.css`, `static/js/site.js` y pruebas.
- **Requisitos:** teclado, `aria-current`, sin JS nuevo si es posible, y una sola fila a 1024 px.
- **Aceptación:** toda página objetivo queda a 2 clics o menos desde cualquier página. No desaparece ningún enlace ni sección existente.
- **Pruebas:** `test_enlazado_interno`, `test_enlaces.py`, e2e de teclado y menú móvil.
- **Gates:** QG comunes.
- **Evidencias:** el árbol, capturas y el recorrido con teclado.
- **Riesgos y reversión:** cambiar la navegación afecta la conversión, así que se compara el volumen de leads antes y después (035). Reversión: revertir el PR.
- **Estado:** Bloqueada (014), 21-12-2026.

### SEO-E1-016 · Componentes del sistema de diseño

- **Objetivo:** crear con Atomic Design los componentes que necesitan servicios, proyectos y hub, siguiendo el Design System.
- **Contexto:** hoy existen componentes para servicios, plataformas y casos, pero no hay bloques de problema y solución, ficha de proyecto, autor, artículo ni índice de contenido.
- **Prioridad:** P1.
- **Alcance:**
  - Átomos: etiqueta de estado de madurez y metadato de fecha y autor.
  - Moléculas: ficha técnica de proyecto, tarjeta de autor y bloque de tecnologías.
  - Organismos: problema-solución, metodología, proyectos relacionados y artículo.
  - Todo documentado en `/_cota/`.
- **Dependencias:** 014.
- **Archivos:** `templates/components/`, `static/css/components.css`, `templates/core/cota.html` y la Skill.
- **Requisitos:** tokens y capas, KDS sin activar su raíz, sin estilos en línea ni hex fuera de tokens, y la Skill por debajo de 120 líneas.
- **Aceptación:** los componentes se ven en `/_cota/` en ambos temas y en 5 anchos, sin violaciones de axe.
- **Pruebas:** `test_tokens.py`, `test_kron.py`, e2e de `/_cota/` y `test_docs_links`.
- **Gates:** QG comunes.
- **Evidencias:** capturas de `/_cota/`.
- **Riesgos y reversión:** la divergencia con KDS se controla comparando matrices según kron.md. Reversión: revertir el PR.
- **Estado:** Bloqueada (014), 21-12-2026.

### SEO-E1-017 · Conversión comercial

- **Objetivo:** que cada página tenga un siguiente paso claro y medible.
- **Contexto:** `Lead.origen` ya existe, y las necesidades del formulario cubren las 8 soluciones actuales.
- **Prioridad:** P1.
- **Alcance:**
  - CTA contextual por servicio y proyecto con `?necesidad=`.
  - Ampliar las opciones de `necesidad` para los servicios nuevos, con una migración reversible si fuera necesaria.
  - Informe en el admin de leads por `origen` y `necesidad`.
- **Dependencias:** 015 y 021.
- **Archivos:** `apps/contacto/` (forms, models, admin, migraciones) y `templates/`.
- **Requisitos:** no cambia el anti-spam, el consentimiento ni la retención. La migración debe ser reversible.
- **Aceptación:** cada CTA preselecciona la necesidad correcta y el admin agrupa los leads por origen.
- **Pruebas:** pruebas de contacto ampliadas, `makemigrations --check` y e2e del formulario.
- **Gates:** QG comunes.
- **Evidencias:** captura del admin con datos de prueba.
- **Riesgos y reversión:** la migración se revierte con `migrate contacto <anterior>`. Reversión: revertir el PR.
- **Estado:** Bloqueada (015), 23-12-2026.

### SEO-E1-018 · Accesibilidad y responsive de lo nuevo

- **Objetivo:** mantener accesibilidad 100 y WCAG 2.2 AA en todas las rutas nuevas.
- **Contexto:** la matriz actual cubre las rutas existentes.
- **Prioridad:** P1.
- **Alcance:**
  - Agregar las rutas nuevas a `RUTAS_HTML_PUBLICAS` y a e2e (5 anchos × 2 temas).
  - Probar con lector de pantalla las nuevas plantillas de servicio, proyecto y artículo.
  - Actualizar `accesibilidad.md`.
- **Dependencias:** 016. Se repite al cerrar 021, 024 y 032.
- **Archivos:** `apps/core/tests/`, `tests/e2e/` y `docs/accesibilidad.md`.
- **Requisitos:** un solo H1, foco visible y sin desborde a 320 px.
- **Aceptación:** cero violaciones graves o críticas y la matriz actualizada.
- **Pruebas:** e2e con axe y lector de pantalla manual.
- **Gates:** QG comunes.
- **Evidencias:** salida de e2e y notas del lector de pantalla.
- **Riesgos y reversión:** ninguno. Reversión: revertir el PR.
- **Estado:** Bloqueada (016), 22-12-2026.

## C3 · Servicios

### SEO-E1-019 · Modelo de contenido de servicios v2

- **Objetivo:** extender `Servicio` para el contrato completo de página.
- **Contexto:** hoy tiene resumen, alcance, entregables, etapas y FAQ.
- **Prioridad:** P0.
- **Alcance:**
  - Campos nuevos con valores por defecto: `problemas`, `capacidades`, `metodologia`, `beneficios`, `tecnologias`, `proyectos` (slugs del ecosistema), `intencion` y `articulos`.
  - Plantilla de detalle que muestra cada bloque solo si tiene contenido.
- **Dependencias:** 016.
- **Archivos:** `apps/servicios/content.py`, `templates/servicios/detalle.html` y pruebas.
- **Requisitos:** dataclasses inmutables. Las 8 páginas se ven igual mientras no se llenen los campos nuevos.
- **Aceptación:** las pruebas actuales siguen en verde y la plantilla renderiza cada bloque nuevo con datos de prueba.
- **Pruebas:** nueva `test_contrato_servicio` y `test_rutas_historicas`.
- **Gates:** QG comunes.
- **Evidencias:** captura con datos de prueba.
- **Riesgos y reversión:** ninguno relevante. Reversión: revertir el PR.
- **Estado:** Bloqueada (016), 22-12-2026.

### SEO-E1-020 · Enriquecer los 8 servicios existentes

- **Objetivo:** convertir cada servicio actual en la mejor respuesta a su intención.
- **Contexto:** la sección 3 del plan asigna a cada uno su servicio pedido. GraphRAG y la auditoría de software solo se incluyen con evidencia.
- **Prioridad:** P0.
- **Alcance:** llenar el contrato v2 de las 8 páginas con contenido original sobre problemas, metodología, tecnologías reales y proyectos propios relacionados. Se conservan los slugs y los `?necesidad=`.
- **Dependencias:** 005 y 019.
- **Archivos:** `apps/servicios/content.py`.
- **Requisitos:** sin cifras ni clientes inventados. Cada tecnología mencionada se usa realmente.
- **Aceptación:** `test_contrato_servicio` en verde para las 8 y aprobación editorial del usuario.
- **Pruebas:** pruebas automáticas y revisión editorial.
- **Gates:** QG comunes.
- **Evidencias:** el diff de contenido y capturas.
- **Riesgos y reversión:** el texto genérico se mitiga revisando la originalidad frente a los competidores de 005. Reversión: revertir el PR.
- **Estado:** Bloqueada (019), 24-12-2026.

### SEO-E1-021 · Páginas de servicios nuevos confirmados

- **Objetivo:** cubrir los servicios confirmados en D-E1-01 que hoy no tienen página.
- **Contexto:** son candidatos IA empresarial (pilar), MCP, IA privada y modelos locales, integración y APIs, capacitación, multiagente y FDE.
- **Prioridad:** P1.
- **Alcance:**
  - Una entrada `Servicio` por cada servicio confirmado, con slug en español según 005.
  - La página pilar de IA empresarial enlaza a los servicios de IA y no compite con ellos.
  - Capacitación se separa de consultoría como página nueva. La página actual se conserva.
- **Dependencias:** 001, 005 y 020.
- **Archivos:** `apps/servicios/content.py`, sitemap (automático), `llms.txt` (automático) y pruebas.
- **Requisitos:** solo servicios confirmados. Cada uno tiene una intención única y al menos un proyecto o guía propios que lo respalden.
- **Aceptación:** cada servicio nuevo pasa el contrato v2, sin canibalización según el mapa.
- **Pruebas:** `test_contrato_servicio`, `test_metadatos_unicos` y e2e.
- **Gates:** QG comunes.
- **Evidencias:** el mapa actualizado y capturas.
- **Riesgos y reversión:** una página sin respaldo real queda fuera; vale más no publicar. Reversión: revertir el PR. Como la URL sería nueva, revertir no requiere 301 salvo que ya esté indexada, y en ese caso hace falta D-E1-09.
- **Estado:** Bloqueada (020), 26-12-2026. D-E1-01 confirmó las 7 páginas nuevas.

### SEO-E1-022 · Enlazado interno temático

- **Objetivo:** construir clústeres temáticos entre servicio, proyecto, guía y BEAIF.
- **Contexto:** hoy los servicios no enlazan proyectos ni guías.
- **Prioridad:** P0.
- **Alcance:**
  - Bloques «Relacionado» en servicios, proyectos y artículos.
  - Enlaces contextuales en el texto.
  - Enlace a BEAIF desde consultoría y gobernanza.
  - Mapa de enlaces documentado.
- **Dependencias:** 021, 024 y 032.
- **Archivos:** `content.py` de cada app, plantillas y pruebas.
- **Requisitos:** anclas descriptivas, sin «clic aquí», y cumplir la política de enlaces de `test_enlaces.py`.
- **Aceptación:** ninguna página indexable queda huérfana y cada página objetivo tiene al menos 3 enlaces entrantes contextuales.
- **Pruebas:** nueva `test_enlazado_interno`.
- **Gates:** QG comunes.
- **Evidencias:** el grafo de enlaces generado por la prueba.
- **Riesgos y reversión:** el exceso de enlaces se limita a un máximo de 8 relacionados por bloque. Reversión: revertir el PR.
- **Estado:** Bloqueada (021), 28-12-2026.

## C4 · Ecosistema

### SEO-E1-023 · Verificación de fuentes de proyectos

- **Objetivo:** que los datos de cada proyecto salgan de su fuente oficial.
- **Contexto:** KronFlow muestra «Community» y su repositorio publica `v2.0.0`. KronPlan dice «Historial 1.0.1» y no tiene release. GitHub no detecta las licencias.
- **Prioridad:** P1.
- **Alcance:**
  - Comando de gestión, como `apps.products.releases`, que toma una instantánea versionada en JSON de GitHub y PyPI: licencia, última versión, página, último push y descripción.
  - El sitio lee la instantánea, no consulta por visita.
  - Se corrigen las inconsistencias.
- **Dependencias:** 001 (D-E1-07).
- **Archivos:** `apps/servicios/` o una app nueva `apps/ecosistema/`, `*.json` versionado y pruebas.
- **Requisitos:** sin tokens en git. Si la consulta falla, se conserva la última instantánea.
- **Aceptación:** la instantánea cubre todos los proyectos publicados y no quedan diferencias con la fuente en la fecha de corte.
- **Pruebas:** nueva `test_ecosistema` con datos simulados.
- **Gates:** QG comunes.
- **Evidencias:** el JSON y el diff de las correcciones.
- **Riesgos y reversión:** el límite de la API de GitHub se respeta, porque la ejecución es manual. Reversión: revertir el PR.
- **Estado:** Pendiente (D-E1-07: 7 proyectos, KronCode y KronDesignSystem), 20-12-2026.

### SEO-E1-024 · Hub del ecosistema y páginas por proyecto

- **Objetivo:** convertir `/tecnologia-propia/` en el hub corporativo de Agnara y Kron, con una página por proyecto.
- **Contexto:** hoy la página es una lista con enlaces externos.
- **Prioridad:** P1.
- **Alcance:**
  - `/tecnologia-propia/` se conserva como hub.
  - Rutas nuevas `/tecnologia-propia/<slug>/`, cada una con: descripción, problema que resuelve, arquitectura, estado de madurez, versión, licencia, repositorio, documentación, capturas o demos existentes y servicios relacionados.
  - KronCode enlaza su sección propia, que no se duplica.
- **Dependencias:** 016 y 023.
- **Archivos:** vistas, URLs y plantillas del ecosistema, sitemap, `llms.txt` y pruebas.
- **Requisitos:**
  - Sin «open source» si la licencia no está confirmada.
  - Las capturas son reales y se versionan.
  - Los enlaces externos llevan `target="_blank"`.
- **Aceptación:** cada proyecto publicado tiene su página con datos verificados.
- **Pruebas:** `test_ecosistema`, QA de rutas y e2e.
- **Gates:** QG comunes.
- **Evidencias:** capturas por proyecto.
- **Riesgos y reversión:** una ficha puede desactualizarse; se mitiga con el comando de 023 en el checklist de publicación. Reversión: revertir el PR.
- **Estado:** Bloqueada (023), 27-12-2026.

### SEO-E1-025 · Repositorios y perfiles técnicos

- **Objetivo:** que los repositorios refuercen a blandskron.cl como entidad.
- **Contexto:** la mayoría de los repositorios apunta a blandskron.com o a GitHub Pages.
- **Prioridad:** P2.
- **Alcance:**
  - Para cada repositorio público confirmado, el usuario o un agente con permiso:
    - fija como página la ficha del proyecto en blandskron.cl;
    - usa un LICENSE detectable (SPDX);
    - completa topics y README con un enlace a la empresa;
    - agrega `CITATION.cff` si aplica.
  - Perfil de la organización en GitHub.
- **Dependencias:** 024. Requiere autorización explícita para escribir en otros repositorios.
- **Archivos:** repositorios externos.
- **Requisitos:** las licencias no cambian sin decisión del titular.
- **Aceptación:** la API de GitHub devuelve `licenseInfo` y `homepageUrl` correctos.
- **Pruebas:** consulta manual con `gh repo list`.
- **Gates:** QG-4 y QG-6.
- **Evidencias:** la salida de `gh`.
- **Riesgos y reversión:** cambiar la página de un repositorio con usuarios externos se revierte con la configuración anterior. Reversión: restaurar los metadatos.
- **Estado:** Pendiente (usuario), 27-12-2026.

## C5 · Autoridad y confianza

### SEO-E1-026 · Empresa: historia, misión, visión y metodología

- **Objetivo:** dar contexto corporativo verificable.
- **Contexto:** `/empresa/` tiene propuesta, modelos, fundador, certificaciones y cultura, pero no historia ni metodología.
- **Prioridad:** P1.
- **Alcance:**
  - Secciones nuevas en `/empresa/`: historia, misión, visión y metodología. La metodología se basa en el ciclo real de trabajo y en BEAIF.
  - Se conservan las secciones actuales.
- **Dependencias:** 001 (D-E1-02) y 014.
- **Archivos:** `templates/core/empresa.html`, `apps/core/views.py` y `apps/servicios/content.py`.
- **Requisitos:** solo datos confirmados.
- **Aceptación:** el usuario aprueba los textos y no se pierde ninguna sección.
- **Pruebas:** QA de rutas, e2e y `test_rutas_historicas`.
- **Gates:** QG comunes.
- **Evidencias:** capturas antes y después.
- **Riesgos y reversión:** ninguno relevante. Reversión: revertir el PR.
- **Estado:** Bloqueada (D-E1-02), 23-12-2026.

### SEO-E1-027 · Fundador y colaboradores

- **Objetivo:** conectar a las personas reales con la empresa y sus proyectos.
- **Contexto:** hoy hay un enlace al sitio del fundador y no hay perfil en blandskron.cl.
- **Prioridad:** P1.
- **Alcance:**
  - Sección o ruta de equipo con un perfil profesional del fundador y de los colaboradores autorizados: rol, áreas, proyectos y perfiles públicos.
  - `Person` con `sameAs` (blandskron.com, GitHub, LinkedIn).
  - Se conserva el enlace del header.
- **Dependencias:** 001 (D-E1-03) y 016.
- **Archivos:** plantillas de empresa, `apps/core/seo.py` y `config/context_processors.py`.
- **Requisitos:** consentimiento de cada persona, sin datos personales sensibles. Se respeta la voz: blandskron.com habla en primera persona singular y blandskron.cl en plural.
- **Aceptación:** cada perfil tiene su autorización registrada en D-E1-03.
- **Pruebas:** `test_schema` y QA de rutas.
- **Gates:** QG comunes.
- **Evidencias:** el registro de autorización (sin datos privados) y capturas.
- **Riesgos y reversión:** si alguien retira su consentimiento, el perfil se quita con D-E1-09.
- **Estado:** Bloqueada (D-E1-03), 25-12-2026.

### SEO-E1-028 · Certificaciones y participaciones verificables

- **Objetivo:** que cada credencial pueda comprobarse.
- **Contexto:** `Certificacion` solo tiene nombre y emisor, y dos de las 8 son rutas formativas, no certificaciones.
- **Prioridad:** P1.
- **Alcance:**
  - Agregar `url_verificacion` y `tipo` (certificación o ruta formativa) a `Certificacion`.
  - Mostrar el enlace de verificación.
  - Sección de conferencias y contribuciones solo con evidencia.
- **Dependencias:** 001 (D-E1-04).
- **Archivos:** `apps/servicios/content.py`, `_confianza.html` y `empresa.html`.
- **Requisitos:** una credencial sin verificación se rotula como formación, y su retiro requiere D-E1-09.
- **Aceptación:** cada credencial mostrada tiene enlace o rótulo correcto.
- **Pruebas:** nueva `test_certificaciones_con_verificacion`.
- **Gates:** QG comunes.
- **Evidencias:** la lista de enlaces comprobados con fecha.
- **Riesgos y reversión:** ninguno. Reversión: revertir el PR.
- **Estado:** Bloqueada (D-E1-04), 26-12-2026.

### SEO-E1-029 · Casos y portafolio

- **Objetivo:** preparar la publicación de casos reales sin inventarlos.
- **Contexto:** la sección se oculta mientras haya menos de 2 casos autorizados. Esa regla se conserva.
- **Prioridad:** P2.
- **Alcance:**
  - Procedimiento y plantilla de autorización de clientes en el admin.
  - El portafolio de proyectos propios vive en el ecosistema (024), separado de los casos de clientes.
  - `Article` o `CreativeWork` para los casos cuando existan.
- **Dependencias:** 026.
- **Archivos:** `apps/casos/` (admin y ayuda) y `docs/`.
- **Requisitos:** se mantiene `CheckConstraint(publicado ⇒ autorizado_por_cliente)`.
- **Aceptación:** el procedimiento está documentado y las pruebas de casos siguen en verde.
- **Pruebas:** pruebas de casos existentes.
- **Gates:** QG comunes.
- **Evidencias:** el procedimiento.
- **Riesgos y reversión:** ninguno. Reversión: revertir el PR.
- **Estado:** Pendiente, 26-12-2026.

### SEO-E1-030 · Confianza legal y coherencia NAP

- **Objetivo:** que nombre, dirección y canales oficiales sean idénticos en todas partes.
- **Contexto:**
  - La dirección es Morandé 835, piso 11, oficina 1107, Santiago.
  - Los correos públicos están en `blandskron.com`.
  - Privacidad y términos ya existen.
- **Prioridad:** P1.
- **Alcance:**
  - Auditar NAP en el sitio, el JSON-LD, los correos, `security.txt`, los repositorios y los perfiles.
  - Revisar privacidad y términos frente a las páginas nuevas (equipo, hub y medición).
  - Mantener la Ley 21.719 sin fecha de vigencia, según D-05 de BEAIF.
- **Dependencias:** 026.
- **Archivos:** `templates/legal/`, `config/context_processors.py`, `apps/core/seo.py` y `apps/core/views.py`.
- **Requisitos:** los cambios legales se aprueban explícitamente y se versiona `POLITICA_PRIVACIDAD_VERSION` si cambia la política.
- **Aceptación:** la tabla NAP no muestra diferencias.
- **Pruebas:** nueva prueba que compara `SITIO` y JSON-LD.
- **Gates:** QG comunes.
- **Evidencias:** la tabla NAP.
- **Riesgos y reversión:** un cambio de política exige un nuevo consentimiento solo para los leads nuevos. Reversión: revertir el PR.
- **Estado:** Pendiente, 26-12-2026.

## C6 · Knowledge Hub

### SEO-E1-031 · Arquitectura del Knowledge Hub

- **Objetivo:** crear `/conocimiento/` con categorías, autores, fechas y referencias.
- **Contexto:** hoy el conocimiento vive en PDF y en BEAIF.
- **Prioridad:** P1.
- **Alcance:**
  - Modelo de artículo en código versionado, con dataclasses en `content.py` y cuerpo HTML de una fuente única. No se agrega un CMS (KISS).
  - Índice por categoría: Agentes de IA, RAG y conocimiento, Adopción y gobernanza, Open source.
  - Ficha de autor que enlaza al perfil de 027.
  - Feed Atom.
  - `Article` en JSON-LD.
  - Migas.
- **Dependencias:** 016. 027 para los autores.
- **Archivos:** nueva app `apps/conocimiento/`, plantillas, `config/urls.py`, sitemap y pruebas.
- **Requisitos:**
  - Cada artículo declara su fecha de publicación y de actualización.
  - Las referencias tienen enlace.
  - Sin comentarios ni scripts de terceros.
- **Aceptación:** el índice y la plantilla de artículo pasan QA, e2e y el validador de schema.
- **Pruebas:** nueva `test_hub`.
- **Gates:** QG comunes.
- **Evidencias:** capturas.
- **Riesgos y reversión:** una ruta nueva no afecta a las existentes. Reversión: revertir el PR.
- **Estado:** Bloqueada (016), 24-12-2026.

### SEO-E1-032 · Guías PDF a HTML indexable

- **Objetivo:** publicar las 3 guías de la portada como artículos HTML, conservando su PDF.
- **Contexto:** sus fuentes ya son HTML en `guias/`, así que se reutilizan sin duplicar el texto (DRY).
- **Prioridad:** P1.
- **Alcance:**
  - Renderizar la fuente de cada guía dentro de la plantilla de artículo.
  - Botón de descarga del PDF.
  - Canonical en el HTML.
  - `Link: rel=canonical` hacia el HTML en la cabecera del PDF, si WhiteNoise o LiteSpeed lo permiten, para evitar duplicados.
  - La tarjeta de la portada se conserva y agrega «Leer en línea».
- **Dependencias:** 031.
- **Archivos:** `apps/conocimiento/`, `guias/*.html`, `templates/core/secciones/_insights.html` y `config/settings.py`.
- **Requisitos:** el PDF y el HTML salen de la misma fuente. Las guías con productos y fechas de terceros llevan su fecha de revisión.
- **Aceptación:** el texto del HTML coincide con el del PDF y la descarga sigue funcionando.
- **Pruebas:** `test_hub` (una ruta por guía y el archivo existe) y comparación del texto.
- **Gates:** QG comunes.
- **Evidencias:** capturas y el diff del texto.
- **Riesgos y reversión:** la duplicación de HTML y PDF se resuelve con la cabecera canonical. Reversión: revertir el PR.
- **Estado:** Bloqueada (031), 26-12-2026.

### SEO-E1-033 · Guía 00 de BEAIF en HTML

- **Objetivo:** que la guía del framework sea indexable en español e inglés.
- **Contexto:** hoy existe solo en PDF y DOCX, y sus fuentes son plantillas Django con el contexto de `content.py`.
- **Prioridad:** P2.
- **Alcance:** la guía 00 renderizada como artículo en el hub o como página `/beaif/guia/` y `/en/beaif/guide/`, enlazada desde la portada de BEAIF y con `hreflang`.
- **Dependencias:** 032.
- **Archivos:** `apps/beaif/` y `guias/beaif/beaif-000-*.html`.
- **Requisitos:** se reutilizan las fuentes y no se elimina ninguna descarga.
- **Aceptación:** las dos rutas responden 200, entran en `rutas()` y pasan e2e.
- **Pruebas:** pruebas de BEAIF ampliadas.
- **Gates:** QG comunes.
- **Evidencias:** capturas en los dos idiomas.
- **Riesgos y reversión:** ninguno. Reversión: revertir el PR.
- **Estado:** Bloqueada (032), 27-12-2026.

### SEO-E1-034 · Artículos originales iniciales

- **Objetivo:** publicar entre 2 y 4 artículos con experiencia de primera mano, solo si alcanza el tiempo y el usuario aporta o aprueba el contenido.
- **Contexto:** Google premia el contenido original y con punto de vista propio.
- **Prioridad:** P3.
- **Alcance:** temas candidatos ligados a evidencia propia: MCP con Agnara, gobernanza con BEAIF, IA local-first con KronCode y RAG con KronDocs.
- **Dependencias:** 033 y 005.
- **Archivos:** `apps/conocimiento/`.
- **Requisitos:** autor real, referencias y nada de contenido de relleno.
- **Aceptación:** el usuario aprueba cada artículo.
- **Pruebas:** `test_hub` y revisión editorial.
- **Gates:** QG comunes.
- **Evidencias:** las aprobaciones.
- **Riesgos y reversión:** el contenido superficial se evita no publicando sin aprobación. Reversión: revertir el PR.
- **Estado:** Bloqueada (033), 29-12-2026.

## C7 · Posicionamiento externo y medición

### SEO-E1-035 · Medición y conversiones

- **Objetivo:** medir tráfico orgánico, indexación y conversiones sin romper la CSP ni la privacidad.
- **Contexto:** la CSP es `'self'` y no hay analítica.
- **Prioridad:** P1.
- **Alcance:**
  - Según D-E1-06, Search Console, Bing y registros de LiteSpeed o AWStats, o bien analítica propia en el mismo dominio.
  - Las conversiones se miden con leads por `origen` y `necesidad` (017).
  - Panel mensual documentado.
- **Dependencias:** 003 y 017.
- **Archivos:** `docs/etapa-1/medicion.md` (nuevo) y, si aplica, la app de analítica propia.
- **Requisitos:**
  - Sin cookies de seguimiento ni datos personales en los informes.
  - La política de privacidad se actualiza si cambia lo que se recoge.
- **Aceptación:** existe el primer informe con datos reales y la fecha de corte.
- **Pruebas:** `test_lead_origen` y pruebas de la app, si se crea.
- **Gates:** QG comunes.
- **Evidencias:** el informe.
- **Riesgos y reversión:** la analítica propia agrega superficie de ataque, por eso se recomienda empezar sin ella. Reversión: revertir el PR.
- **Estado:** Bloqueada (003, 017), 24-12-2026. D-E1-06: sin scripts.

### SEO-E1-036 · Visibilidad en motores generativos

- **Objetivo:** tener una línea base honesta de menciones y citas en ChatGPT, Claude, Gemini, Perplexity y Copilot.
- **Contexto:** no hay medición y no existe una herramienta oficial común a todos.
- **Prioridad:** P1.
- **Alcance:**
  - Panel fijo de 20 consultas sacadas del mapa de palabras clave.
  - Registro mensual manual con fecha, motor, modo, si hubo mención, URL citada y competidor citado.
  - Para Google se complementa con el informe de IA generativa de Search Console.
- **Dependencias:** 005.
- **Archivos:** `docs/etapa-1/visibilidad-generativa.md` (nuevo).
- **Requisitos:** las consultas no se manipulan ni se repiten hasta obtener una respuesta favorable. Se registra la primera respuesta.
- **Aceptación:** está registrada la línea base de diciembre de 2026.
- **Pruebas:** manuales.
- **Gates:** QG-4 y QG-6.
- **Evidencias:** el registro y las capturas.
- **Riesgos y reversión:** las respuestas no son deterministas, por eso se registran el modo y la fecha. Reversión: no aplica.
- **Estado:** En progreso · develop · 15-12-2026. El panel de 20 consultas, el protocolo y el registro están en [visibilidad-generativa.md](visibilidad-generativa.md). La ronda del 15-12-2026 midió ChatGPT y Gemini (40 consultas, 1 mención en cada uno, solo en la consulta de marca). Faltan las 60 consultas de Perplexity, Copilot y Claude, que exigen iniciar sesión.

### SEO-E1-037 · Directorios y backlinks legítimos

- **Objetivo:** aumentar autoridad con presencia real y verificable.
- **Contexto:** directorios con reseñas verificadas y listados técnicos son canales usados por el mercado.
- **Prioridad:** P2.
- **Alcance:**
  - Perfil de empresa en Google y en Bing Places, con la oficina real.
  - LinkedIn de la empresa.
  - Directorios técnicos y de proveedores elegidos en D-E1-08.
  - Listados open source legítimos, como índices de servidores MCP o paquetes Python, solo si el proyecto cumple sus criterios.
  - Gremios o comunidades con participación real.
  - Lista de oportunidades con su estado.
- **Dependencias:** 001 (D-E1-08), 024 y 030.
- **Archivos:** `docs/etapa-1/presencia-externa.md` (nuevo).
- **Requisitos:** sin compra de enlaces, intercambios masivos ni reseñas falsas. El NAP es idéntico al de 030.
- **Aceptación:** cada perfil creado tiene URL y fecha registradas.
- **Pruebas:** manuales.
- **Gates:** QG-4 y QG-6.
- **Evidencias:** la lista de perfiles.
- **Riesgos y reversión:** crear cuentas requiere permiso explícito, así que el agente prepara los datos y el usuario crea las cuentas. Reversión: cerrar o editar el perfil.
- **Estado:** Bloqueada (024, 030), 30-12-2026. D-E1-08: Google y Bing Places, LinkedIn, directorios con reseñas y listados open source.

## C8 · Preparación para producción

### SEO-E1-038 · Revisión integral de preparación para producción

- **Objetivo:** decidir con evidencia si la etapa se cierra y se despliega.
- **Contexto:** el plazo es el 31 de diciembre de 2026.
- **Prioridad:** P0.
- **Alcance:**
  - Ejecutar la matriz de trazabilidad completa: RQ-01 a RQ-15 con su prueba y su verificación.
  - Lighthouse final contra la línea base.
  - Validar schema, sitemap, robots y canonical en producción.
  - Revisar Search Console (cobertura y sitemaps).
  - Revisar accesibilidad, seguridad y la lista de despliegue.
  - Confirmar que no hubo eliminaciones (RQ-14).
  - Informe de cierre con lo cumplido, lo pendiente y su paso a la etapa 2.
- **Dependencias:** todas las P0 y P1. Las P2 y P3 que no estén terminadas pasan a la etapa 2 con su ficha.
- **Archivos:** `docs/etapa-1/README.md` (estado y cierre) y `docs/despliegue.md`.
- **Requisitos:** los resultados se informan tal cual, con sus limitaciones.
- **Aceptación:** los objetivos O1 a O7 cumplen su métrica o tienen una excepción documentada que el usuario aprueba. El PR `develop → main` queda con CI en verde y el usuario autoriza el despliegue.
- **Pruebas:** CI completa y la lista manual.
- **Gates:** QG comunes.
- **Evidencias:** el informe de cierre con enlaces a los PR, capturas y mediciones.
- **Riesgos y reversión:** si la decisión es no avanzar, se despliega solo lo estable y el resto queda en `develop`. Reversión: redesplegar `3348a26` o el último commit estable de `main`.
- **Estado:** Bloqueada (todas las P0 y P1), 31-12-2026.
