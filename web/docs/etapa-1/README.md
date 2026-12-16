# Etapa 1 · Fundamentos y posicionamiento orgánico

Roadmap oficial para consolidar a BLANDSKRON SpA como referente en Chile en ingeniería de software, IA agéntica, automatización empresarial y open source. Busca aumentar su descubrimiento orgánico en buscadores tradicionales y en motores generativos.

| Dato | Valor |
| --- | --- |
| Fecha límite | 31 de diciembre de 2026 |
| Creado | 13 de diciembre de 2026, sobre `develop` en `3b92b01` (contenido igual a `main` en `3348a26`) |
| Estado | En ejecución. SEO-E1-001 decidió 5 de las 8 preguntas (D-E1-01, 05, 06, 07 y 08). Faltan los datos de D-E1-02, 03 y 04. SEO-E1-002, 005 y 006 terminadas ([línea base](linea-base.md), [palabras clave](palabras-clave.md) y DT-E1-01). SEO-E1-036 midió ChatGPT y Gemini en el [panel de visibilidad generativa](visibilidad-generativa.md); faltan Perplexity, Copilot y Claude. |
| Fichas de tareas | [tareas.md](tareas.md) |
| Reglas del proyecto | [AGENTS.md](../../../AGENTS.md), [Skill de diseño](../../../.agents/skills/blandskron-cl-v2/SKILL.md), [accesibilidad](../accesibilidad.md), [despliegue](../despliegue.md), [KronDesignSystem](../kron.md) |

## 1. Reglas de la etapa

1. **Nada se elimina sin confirmación.** Ninguna tarea elimina páginas, secciones, rutas ni componentes existentes sin una confirmación explícita del usuario, registrada en la sección 7. Esto incluye la portada y sus 11 secciones, KronCode, BEAIF, guías, casos y legales. Evolucionar y mejorar está permitido.
2. **Las URL publicadas no cambian.** Toda ruta nueva convive con las actuales. Si alguna vez se cambia una URL, requiere confirmación, redirección `301` y una prueba.
3. **Contenido verificable.** No se inventan clientes, métricas, certificaciones, testimonios, capacidades ni casos. Lo que no se puede verificar queda fuera hasta que el usuario lo confirme con evidencia.
4. **Calidad antes que cantidad.** Cada página nueva responde a una intención de búsqueda propia. No se crean páginas por variantes de palabras clave. Google lo considera abuso de contenido a escala, según su [guía para IA generativa](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).
5. **Arquitectura actual.** Django 6.0 con renderizado en servidor, CSP `'self'`, tokens, capas CSS, Manual de marca v1.0 y el contrato de KronDesignSystem. No se agregan frameworks de frontend, CDN ni scripts de terceros.
6. **Flujo.** Una tarea, una rama y un PR hacia `develop`, con la definición de hecho de AGENTS.md. Producción solo cambia con una solicitud explícita, y hoy el usuario despliega manualmente.

## 2. Auditoría del estado actual

Se revisó el código de `develop`, las respuestas HTTP de producción y los repositorios públicos de GitHub y PyPI. La revisión se hizo el 13 de diciembre de 2026.

### 2.1 Lo que ya cumplimos

| Área | Evidencia |
| --- | --- |
| Renderizado indexable | Django renderiza todo el HTML en el servidor. El contenido no depende de JavaScript: la clase `.no-js` es funcional y lo verifican las pruebas e2e. No hace falta agregar SSR, SSG ni prerendering. |
| Archivos técnicos | Existen `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/humans.txt` y `/.well-known/security.txt`. Producción responde 200 en los tres primeros. |
| Canonical y redirecciones | Hay `canonical` en cada página y `CanonicalHostMiddleware` redirige `www` → canónico con `301`. Las rutas `.html` legadas redirigen con `301`. |
| Metadatos | Título y descripción por ruta, Open Graph y Twitter Card. Lo verifica `test_qa_rutas_y_consistencia.py`. |
| JSON-LD | `Organization` con dirección, `WebSite`, `Service` y `FAQPage` en las 8 soluciones, y `BreadcrumbList` en páginas interiores, KronCode y BEAIF (`apps/core/seo.py`). |
| Bilingüe | KronCode y BEAIF tienen inglés con `hreflang`, `lang` y selector de idioma. |
| Seguridad | CSP estricta sin `unsafe-*`, `Referrer-Policy`, `frame-ancestors 'none'`, anti-spam en contacto y retención de leads. |
| Accesibilidad | Matriz WCAG 2.2 AA y axe-core en 5 anchos × 2 temas, sin violaciones graves. |
| Rendimiento local | Lighthouse 12.8.2 móvil en la portada local dio 97–99 en rendimiento, 100 en accesibilidad, 100 en buenas prácticas y 100 en SEO ([kron.md](../kron.md#resultados-y-límites)). |
| Diseño | Sistema Corporativo v2, adaptador KronDesignSystem, fuentes locales y separador B protegido. |
| Servicios | 8 páginas `/servicios/<slug>/` con alcance, entregables, etapas, FAQ y CTA con `?necesidad=`. |
| Ecosistema | `/tecnologia-propia/` lista 7 proyectos (Agnara y Kron). KronCode tiene sección propia de 16 rutas. |
| Conocimiento | 3 guías PDF en la portada. BEAIF tiene 67 instrumentos descargables, 28 páginas y la guía 00 en dos idiomas. |
| Confianza | Página `/empresa/`, 8 certificaciones con su emisor, privacidad, términos y accesibilidad. Casos se ocultan mientras haya menos de 2 autorizados. |
| Medición de conversión | `Lead.origen` registra la ruta de origen de cada contacto. |

### 2.2 Lo que cumplimos a medias

| Área | Brecha |
| --- | --- |
| Navegación | El header solo enlaza anclas de la portada (`/#soluciones`, `/#plataformas`). No enlaza `/servicios/`, `/tecnologia-propia/`, `/empresa/` ni BEAIF. El enlazado interno hacia las páginas que deben posicionar es débil. |
| Sitemap | No tiene `lastmod` ni alternativas `hreflang` para los pares ES/EN. |
| robots.txt | Permite todo, pero no declara una política explícita para crawlers de búsqueda generativa. No se ha comprobado que LiteSpeed o cPanel no los bloqueen. |
| Open Graph | Todas las páginas comparten `brand/social.png`. |
| Schema | Faltan `Person` (fundador), `founder`, `sameAs` hacia GitHub y PyPI, `SoftwareSourceCode` de los proyectos y `Article` para el conocimiento. |
| Servicios | Cubren 6 de los 13 servicios pedidos y les faltan problema, metodología, tecnologías y proyectos relacionados. La correspondencia está en la sección 3. |
| Ecosistema | No hay páginas por proyecto. Hay datos que no coinciden con las fuentes: KronFlow dice «Community» y su repositorio publica `v2.0.0`; KronPlan dice «Historial 1.0.1» y no tiene release en GitHub. KronDesignSystem no aparece en el sitio. |
| Licencias | Agnara declara Apache-2.0 en PyPI. Agnara, KronDocs, KronForge y KronDesignSystem tienen archivo `LICENSE`, pero GitHub no detecta su licencia (sin SPDX). En KronCode no se identificó licencia ([kroncode/README.md](../kroncode/README.md)). |
| Certificaciones | Se muestran el nombre y el emisor, pero no hay URL ni ID de verificación. |
| Rendimiento en producción | La primera respuesta de la portada tardó 1,55 s (TTFB con arranque en frío de Passenger) y las siguientes rutas entre 0,1 y 0,2 s. Falta la línea base de Lighthouse y de Core Web Vitals en producción. |

### 2.3 Lo que no cumplimos

| Área | Brecha |
| --- | --- |
| HTTPS | `http://blandskron.cl/` responde 200 sin redirigir y sin `Strict-Transport-Security`. Duplica cada URL entre HTTP y HTTPS. |
| Despliegue | Producción responde 404 en `/beaif/`, `/en/beaif/` y `/static/beaif/`, porque el ciclo de BEAIF aún no se despliega. |
| Herramientas | No hay verificación registrada en Google Search Console ni en Bing Webmaster Tools, ni medición de visibilidad en motores generativos. |
| Conocimiento | No existe un hub HTML. Las guías son solo PDF y no hay autores, fechas, categorías ni feed. |
| Autoridad | No hay historia, misión, visión ni metodología documentadas. Falta el perfil del fundador en el sitio (hoy enlaza a blandskron.com) y no hay colaboradores ni conferencias. |
| Posicionamiento externo | No hay mapa de palabras clave, línea base frente a competidores, estrategia de directorios ni perfil de empresa en buscadores. |

## 3. Servicios pedidos y servicios existentes

Las 8 páginas actuales se conservan con su URL y evolucionan. Las páginas nuevas solo se crean si el usuario confirma en D-E1-01 que BLANDSKRON presta ese servicio hoy. El 13-12-2026 el usuario confirmó los 13 servicios (D-E1-01).

| Servicio pedido | Hoy | Acción propuesta | Tarea |
| --- | --- | --- | --- |
| Inteligencia artificial empresarial | No existe | Página pilar que enlaza los servicios de IA | SEO-E1-021 |
| Ingeniería y desarrollo de software a medida | `ingenieria-de-software` | Enriquecer | SEO-E1-020 |
| IA agéntica y agentes de IA | `ia-generativa-y-agentes` | Enriquecer y enfocar en agentes | SEO-E1-020 |
| Sistemas multiagente | No existe | Página nueva si se confirma | SEO-E1-021 |
| RAG, GraphRAG y gestión del conocimiento | `rag-y-conocimiento-corporativo` | Enriquecer. GraphRAG solo con evidencia | SEO-E1-020 |
| Model Context Protocol (MCP) | Mencionado en agentes | Página nueva respaldada por Agnara | SEO-E1-021 |
| Automatización empresarial | `automatizacion-inteligente` | Enriquecer | SEO-E1-020 |
| IA privada y modelos locales | No existe | Página nueva si se confirma (KronCode es local-first) | SEO-E1-021 |
| Integración de sistemas, APIs y microservicios | Parte de software | Página nueva si se confirma | SEO-E1-021 |
| Ciberseguridad y auditoría de software | `ciberseguridad-y-gobierno-de-ia` | Enriquecer con el enfoque de ciberseguridad | SEO-E1-020 |
| Consultoría, gobernanza y adopción de IA | `consultoria-y-formacion` | Enriquecer con gobernanza y enlazar BEAIF | SEO-E1-020 |
| Capacitación tecnológica empresarial | Dentro de consultoría | Página nueva si se confirma | SEO-E1-021 |
| Forward Deployed Engineering | No existe | Página nueva solo si es una oferta real | SEO-E1-021 |
| (no pedido) Datos y analítica | `datos-y-analitica` | Se conserva y enriquece | SEO-E1-020 |
| (no pedido) Cloud y DevOps | `cloud-y-devops` | Se conserva y enriquece | SEO-E1-020 |

Al dividir temas hay riesgo de canibalización: «agentes», «multiagente», «MCP» e «IA empresarial» compiten por términos cercanos. El mapa de palabras clave de SEO-E1-005 asigna a cada página una intención principal y prohíbe que dos páginas compitan por la misma.

## 4. Mercado y diferenciación

Revisión de presencia pública hecha el 13 de diciembre de 2026, sin copiar contenido, diseño ni propuestas comerciales. Las cifras de terceros son autodeclaradas y no se usan como comparación publicada.

| Empresa | Señal pública observada | Lectura para BLANDSKRON |
| --- | --- | --- |
| [Cercai](https://cercai.cl/) | Una página por servicio (agentes, desarrollo, consultoría, apps) que menciona integraciones locales y la Ley 21.719 | Las páginas por intención son la norma del mercado. Nos diferenciamos con evidencia técnica abierta. |
| [REX Labs](https://rexlabs.cl/agencia-ia-chile) | Se posiciona como «agencia de IA» de agentes sobre las herramientas del cliente | El término «agentes de IA» está disputado. Conviene una intención más técnica: MCP, gobernanza, open source. |
| [SilocyData](https://silocydata.cl/blog/como-elegir-consultora-ia-datos-chile) | Blog con guías de decisión, cumplimiento de la Ley 21.719 y un LLM gateway local u on-premise | El contenido de decisión atrae búsquedas. La IA privada es un tema competido. |
| [Asimov Consultores](https://www.asimov.cl/servicios) | Software a medida e integración, con una alianza anunciada con AWS ([nota](https://mundoenlinea.cl/2026/11/24/aws-y-asimov-consultores-cierran-alianza-para-acelerar-adopcion-de-la-ia-en-chile/)) | Las alianzas y la prensa dan autoridad. Solo las usaremos si existen. |
| [Acid Labs y 2Brains](https://www.df.cl/df-lab/tech-negocios/acid-labs-compra-empresa-chilena-de-desarrollo-de-software-y-tecnologias) | Escala regional: Acid Labs compró 2Brains y suman más de 250 especialistas | No competimos por tamaño, sino por especialización y transparencia. |
| MAS Analytics, Kranio y Raven | Datos e IA, rankings de talento y reseñas en directorios ([Adiron AI](https://adironai.com/servicios/desarrollo-ia.html)) | Los directorios con reseñas verificadas son un canal legítimo. |
| 42Labs, Forcast e «Inteligencia Artificial Chile» | Sin resultados concluyentes en la búsqueda | Se repite la búsqueda en SEO-E1-005 con su sitio exacto. |

Diferenciadores verificables de BLANDSKRON:

- Agnara está publicado en PyPI (1.0.4, Apache-2.0) y expone capacidades por HTTP y MCP.
- El ecosistema Kron es público en GitHub.
- BEAIF es un framework abierto CC BY 4.0, con 67 instrumentos bilingües.
- Tenemos experiencia práctica con MCP y agentes.
- KronCode es local-first.
- El sitio sigue los estándares técnicos que se ven en esta auditoría: WCAG, CSP y documentación agents-first.

### Qué dice Google sobre la búsqueda generativa

La [guía oficial](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) indica:

- AEO y GEO siguen siendo SEO.
- No se necesitan `llms.txt`, marcado especial ni contenido fragmentado. Google Search ignora `llms.txt`, pero mantenerlo para otros servicios no perjudica.
- Para aparecer, la página debe estar indexada y ser elegible para mostrarse con snippet.
- El sitio debe estar incluido en las funciones generativas desde Search Console, que ofrece un informe de rendimiento de IA generativa.
- Los datos estructurados siguen sirviendo para los resultados enriquecidos y deben coincidir con el texto visible.

Por eso el roadmap prioriza contenido original, indexación limpia y medición real, y no trucos específicos para IA.

## 5. Objetivos medibles de cierre

| ID | Objetivo | Métrica de aceptación al 31-12-2026 |
| --- | --- | --- |
| O1 | Identidad y posicionamiento | H1, título y descripción únicos según el mapa de palabras clave en el 100 % de las rutas indexables. El header enlaza a las páginas que deben posicionar. |
| O2 | SEO técnico | Cero URL duplicadas por protocolo o host. El sitemap incluye `lastmod` y `hreflang`. El JSON-LD es válido y sin errores en el validador de Schema.org. Lighthouse en producción, mediana de 3 ejecuciones por plantilla: rendimiento ≥ 95, accesibilidad 100, buenas prácticas 100 y SEO 100. Si una plantilla no lo alcanza, se informa la causa sin maquillar la medición. |
| O3 | Servicios | Cada servicio confirmado tiene su página con problema, solución, capacidades, metodología, beneficios, tecnologías, FAQ y CTA, y una intención única. |
| O4 | Ecosistema | Cada proyecto público confirmado tiene una página con repositorio, licencia, versión y madurez verificadas contra su fuente. |
| O5 | Autoridad | Empresa con historia, misión, visión y metodología. Perfil `Person` del fundador. Certificaciones con enlace de verificación o retiradas de la vista previa confirmación. |
| O6 | Knowledge Hub | `/conocimiento/` con las 3 guías y la guía 00 de BEAIF en HTML indexable, cada una con autor, fecha, categoría, referencias y su PDF descargable. |
| O7 | Medición | Search Console y Bing verificados con el sitemap enviado. Línea base de palabras clave, competidores y visibilidad generativa registrada. Panel mensual definido. |

Hay un límite que no depende de nosotros: indexar y aparecer en motores generativos toma días o semanas y Google no lo garantiza. Al 31 de diciembre se exige que las páginas estén enviadas, rastreables y sin errores en Search Console. La evolución del tráfico orgánico se mide en la etapa siguiente.

## 6. Ciclos, Gantt y ruta crítica

| Ciclo | Fechas | Tareas |
| --- | --- | --- |
| C0 · Decisiones y línea base | 13 al 16 dic | 001 a 005 |
| C1 · SEO técnico | 15 al 19 dic | 006 a 013 |
| C2 · Identidad, arquitectura y UX | 17 al 22 dic | 014 a 018 |
| C3 · Servicios | 19 al 26 dic | 019 a 022 |
| C4 · Ecosistema | 18 al 27 dic | 023 a 025 |
| C5 · Autoridad y confianza | 21 al 28 dic | 026 a 030 |
| C6 · Knowledge Hub | 22 al 29 dic | 031 a 034 |
| C7 · Posicionamiento externo y medición | 16 al 30 dic | 035 a 037 |
| C8 · Preparación para producción | 29 al 31 dic | 038 |

```mermaid
gantt
    title Etapa 1 · Fundamentos y posicionamiento orgánico (2026)
    dateFormat YYYY-MM-DD
    axisFormat %d-%m
    section C0 Decisiones y línea base
    001 Decisiones de negocio            :crit, e001, 2026-12-13, 2d
    002 Línea base técnica               :e002, 2026-12-13, 2d
    003 Search Console y Bing            :e003, 2026-12-14, 2d
    004 HTTPS, HSTS y despliegue pendiente :crit, e004, 2026-12-14, 2d
    005 Mapa de palabras clave           :crit, e005, after e001, 2d
    section C1 SEO técnico
    006 Decisión de renderizado          :e006, 2026-12-15, 1d
    007 Sitemap con lastmod y hreflang   :e007, after e006, 1d
    008 Política de crawlers             :e008, after e006, 1d
    009 Metadatos y OG por URL           :e009, after e005, 2d
    010 JSON-LD de entidades             :e010, after e009, 2d
    011 Canonical y duplicados           :e011, after e004, 1d
    012 Rendimiento y CWV                :e012, after e002, 3d
    013 Cabeceras de seguridad           :e013, after e011, 1d
    section C2 Identidad y UX
    014 Propuesta de valor               :crit, e014, after e005, 2d
    015 Arquitectura y navegación        :crit, e015, after e014, 2d
    016 Componentes del sistema          :e016, after e014, 2d
    017 Conversión                       :e017, after e015, 1d
    018 Accesibilidad y responsive       :e018, after e016, 1d
    section C3 Servicios
    019 Modelo de contenido v2           :crit, e019, after e016, 1d
    020 Enriquecer 8 servicios           :crit, e020, after e019, 3d
    021 Servicios nuevos confirmados     :crit, e021, after e020, 3d
    022 Enlazado interno                 :crit, e022, after e021, 1d
    section C4 Ecosistema
    023 Verificar fuentes de proyectos   :e023, 2026-12-18, 2d
    024 Hub y páginas de proyectos       :e024, after e023, 3d
    025 Repositorios y perfiles          :e025, after e023, 3d
    section C5 Autoridad
    026 Empresa y metodología            :e026, after e014, 2d
    027 Fundador y colaboradores         :e027, after e026, 2d
    028 Certificaciones y participaciones :e028, after e026, 1d
    029 Casos y portafolio               :e029, after e026, 1d
    030 Confianza legal y NAP            :e030, after e026, 1d
    section C6 Knowledge Hub
    031 Arquitectura del hub             :e031, after e016, 2d
    032 Guías PDF a HTML                 :e032, after e031, 2d
    033 Guía 00 BEAIF en HTML            :e033, after e032, 1d
    034 Artículos originales             :e034, after e033, 2d
    section C7 Externo y medición
    035 Medición y conversiones          :e035, after e003, 3d
    036 Visibilidad generativa           :e036, after e005, 1d
    037 Directorios y backlinks          :e037, after e030, 2d
    section C8 Cierre
    038 Preparación para producción      :crit, e038, 2026-12-29, 3d
```

**Ruta crítica:** 001 → 005 → 014 → 015 → 016 → 019 → 020 → 021 → 022 → 038, más 004, que bloquea la validación en producción de 011, 012 y 038.

En días hábiles no hay holgura: el 24 y el 25 de diciembre, y el fin de semana del 26 y 27, reducen la capacidad. Si D-E1-01 se resuelve después del 15 de diciembre, la tarea 021 pasa a la etapa 2 y el cierre se hace con 020.

### Orden exacto de ejecución

Las tareas se ejecutan una a una en este orden, porque cada PR depende del anterior. Las tareas del usuario (001, 003, 004 y 025) pueden avanzar en paralelo.

| N° | Tarea | N° | Tarea | N° | Tarea |
| --- | --- | --- | --- | --- | --- |
| 1 | 001 Decisiones | 14 | 015 Navegación | 27 | 024 Proyectos |
| 2 | 002 Línea base | 15 | 016 Componentes | 28 | 025 Repositorios |
| 3 | 004 HTTPS y despliegue | 16 | 018 Accesibilidad | 29 | 027 Fundador |
| 4 | 003 Search Console | 17 | 019 Modelo servicios | 30 | 028 Certificaciones |
| 5 | 006 Renderizado | 18 | 020 Enriquecer servicios | 31 | 029 Casos |
| 6 | 005 Palabras clave | 19 | 026 Empresa | 32 | 031 Hub |
| 7 | 036 Visibilidad generativa | 20 | 021 Servicios nuevos | 33 | 032 Guías HTML |
| 8 | 011 Canonical | 21 | 017 Conversión | 34 | 033 Guía 00 HTML |
| 9 | 013 Seguridad | 22 | 023 Verificar proyectos | 35 | 034 Artículos |
| 10 | 008 Crawlers | 23 | 030 Legal y NAP | 36 | 022 Enlazado interno |
| 11 | 007 Sitemap | 24 | 035 Medición | 37 | 037 Directorios |
| 12 | 009 Metadatos | 25 | 010 JSON-LD | 38 | 038 Cierre |
| 13 | 014 Propuesta de valor | 26 | 012 Rendimiento | | |

La tarea 022 va al final porque enlaza todas las páginas nuevas. La 010 va después de crear las entidades de servicios. La 012 mide de nuevo cuando ya existen las plantillas definitivas.

## 7. Decisiones del usuario

Las decisiones bloquean las tareas indicadas. El agente propone, el usuario decide y la decisión se registra aquí con su fecha.

| ID | Pregunta | Bloquea | Decisión |
| --- | --- | --- | --- |
| D-E1-01 | ¿Qué servicios de la sección 3 presta hoy BLANDSKRON, con qué alcance y con qué evidencia? Hay que confirmar sobre todo multiagente, GraphRAG, IA privada y modelos locales, integración, capacitación y FDE. | 005, 021 | **Decidido (13-12-2026, usuario).** Se confirman los 13 servicios. Las páginas nuevas son: IA empresarial (pilar), MCP, IA privada y modelos locales, integración de sistemas y APIs, capacitación empresarial, sistemas multiagente y Forward Deployed Engineering. GraphRAG va dentro de la página de RAG. La evidencia de cada servicio (proyecto, repositorio o experiencia descrita por el usuario) se aporta al redactar su página en 020 y 021. Lo que no tenga respaldo se describe como capacidad, sin cifras ni clientes. |
| D-E1-02 | Datos reales para Empresa: año de fundación, historia, misión, visión y metodología. | 026 | Pendiente |
| D-E1-03 | Perfil del fundador y colaboradores reales que pueden aparecer con su autorización, con sus perfiles públicos (LinkedIn, GitHub). | 027 | Pendiente |
| D-E1-04 | URL o ID de verificación de cada certificación, y conferencias o contribuciones comprobables. | 028 | Pendiente |
| D-E1-05 | Política de crawlers de IA: permitir rastreo para búsqueda (OAI-SearchBot, Claude-SearchBot, PerplexityBot) y decidir sobre entrenamiento (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended). Recomendación: permitir ambos, porque el contenido es público y busca ser citado. | 008 | **Decidido (13-12-2026, usuario).** Se permiten todos los crawlers, de búsqueda y de entrenamiento, con grupos explícitos en `robots.txt`. Se mantienen los `Disallow` actuales de `/contacto/gracias/` y `/_cota/`. |
| D-E1-06 | Herramienta de medición compatible con CSP `'self'` y privacidad. Recomendación: Search Console, Bing y registros del servidor, sin scripts de terceros. Alternativa: analítica propia en el mismo dominio. | 035 | **Decidido (13-12-2026, usuario).** No se agregan scripts ni cookies. La medición usa Search Console, Bing Webmaster Tools, los registros de LiteSpeed o AWStats y los leads por `origen` y `necesidad`. |
| D-E1-07 | Proyectos del ecosistema que se publican, por ejemplo si se agregan KronDesignSystem, Auralith o Signals, y licencia confirmada de cada uno. | 023, 024 | **Decidido (13-12-2026, usuario).** Se publican los 7 proyectos actuales, KronCode (que conserva su sección) y KronDesignSystem. Auralith y Signals quedan fuera. «Open source» se usa solo donde la licencia esté verificada en su fuente: Agnara declara Apache-2.0 en PyPI y KronDesignSystem declara MIT en npm según [kron.md](../kron.md); hay que confirmarlo en 023. Los demás proyectos se rotulan «código público» hasta que 023 o 025 confirmen su licencia. |
| D-E1-08 | Perfil de empresa en Google (Business Profile) y en qué directorios registrarse. | 037 | **Decidido (13-12-2026, usuario).** Se crean:<br>• Perfil de empresa en Google y Bing Places, con la oficina de Morandé 835, piso 11, oficina 1107, Santiago.<br>• Página de empresa en LinkedIn.<br>• Directorios con reseñas verificadas, como Clutch o GoodFirms, solo con reseñas de clientes reales.<br>• Listados open source, como índices de servidores MCP o de paquetes Python, solo para proyectos que cumplan sus criterios.<br>El agente prepara los datos y el usuario crea las cuentas. |
| D-E1-09 | Cualquier eliminación o cambio de URL que surja en la etapa. | Según el caso | Sin solicitudes |

### Decisiones técnicas

Las toma el agente dentro de las reglas de la etapa y quedan respaldadas por una prueba.

| ID | Decisión | Tarea | Respaldo |
| --- | --- | --- | --- |
| DT-E1-01 | **Renderizado (15-12-2026).** No se agrega SSR, SSG ni prerendering. Django ya entrega el HTML completo en la respuesta del servidor, y otro mecanismo agregaría complejidad sin beneficio. Sin JS, el `<body>` conserva la clase `no-js`: `.no-js .reveal` muestra las secciones con animación y `.no-js .panel[hidden]` muestra los 6 paneles de industrias. El rotador del hero muestra la primera frase como texto; las demás son variantes decorativas en `data-phrases` y no se exigen como contenido indexable. | SEO-E1-006 | `apps/core/tests/test_indexable_sin_js.py` recorre `RUTAS_HTML_PUBLICAS` y las páginas de KronCode y KronFlow: exige un H1, párrafos, texto principal y enlaces dentro de `<main>`, ningún script en línea y ningún bloque `hidden` salvo los paneles de pestañas. |

## 8. Matriz de trazabilidad

| Requisito | Objetivo | Tareas | Prueba automatizada | Verificación manual |
| --- | --- | --- | --- | --- |
| RQ-01 · Un H1, título y descripción únicos por URL indexable | O1, O2 | 009, 014 | `test_qa_rutas_y_consistencia.py` + nueva `test_metadatos_unicos` | Search Console: sin títulos duplicados |
| RQ-02 · Navegación a páginas objetivo y migas en interiores | O1 | 015, 022 | Nueva `test_enlazado_interno` (sin páginas huérfanas, mínimo de enlaces entrantes) | Recorrido con teclado y lector de pantalla |
| RQ-03 · Una sola versión canónica (HTTPS, sin `www`) | O2 | 004, 011, 013 | `test_seguridad*` y nueva `test_canonical_parametros` | `curl -I` de HTTP, `www` y parámetros en producción |
| RQ-04 · Sitemap con `lastmod` y `hreflang` válido | O2 | 007 | Nueva `test_sitemap` (XML válido, pares ES/EN, solo URL 200 indexables) | Search Console: sitemap procesado sin errores |
| RQ-05 · Política de crawlers explícita y no bloqueada por el host | O2, O7 | 008 | Nueva `test_robots` | `curl -A` con cada user-agent contra producción |
| RQ-06 · JSON-LD válido y fiel al texto visible | O2, O4, O5, O6 | 010, 024, 027, 031 | Nueva `test_schema` (tipos, `@id` y coincidencia con el texto) | Validador de Schema.org y prueba de resultados enriquecidos |
| RQ-07 · Lighthouse ≥ 95/100/100/100 y CWV en «bueno» | O2 | 002, 012, 038 | Pruebas e2e (desborde, axe) y presupuesto de peso por plantilla | Lighthouse en producción, mediana de 3 ejecuciones, móvil y escritorio |
| RQ-08 · Contrato completo de cada página de servicio | O3 | 019, 020, 021 | Nueva `test_contrato_servicio` | Revisión editorial de originalidad y veracidad |
| RQ-09 · Intención única sin canibalización | O1, O3 | 005, 020, 021 | `test_metadatos_unicos` contra el mapa de palabras clave | Search Console: consultas por página |
| RQ-10 · Datos de proyectos iguales a su fuente oficial | O4 | 023, 024 | Nueva `test_ecosistema` sobre la instantánea versionada | Contraste con GitHub y PyPI en la fecha de corte |
| RQ-11 · Afirmaciones de autoridad verificables | O5 | 026 a 030 | `PLACEHOLDER_RE` y nueva `test_certificaciones_con_verificacion` | Revisión de cada enlace de verificación |
| RQ-12 · Guías en HTML con PDF disponible, autor, fecha y fuentes | O6 | 031 a 033 | Nueva `test_hub` (rutas, `Article`, descarga existente) | Lectura completa y comparación con el PDF |
| RQ-13 · Medición activa y línea base registrada | O7 | 003, 005, 035, 036 | `test_lead_origen` | Capturas de Search Console y Bing, y panel de consultas |
| RQ-14 · Sin eliminaciones no confirmadas | Todos | Todas | Nueva `test_rutas_historicas` (toda ruta publicada antes de la etapa sigue respondiendo 200 o 301) | Revisión del diff de cada PR |
| RQ-15 · Definición de hecho de AGENTS.md | Todos | Todas | CI completa | Revisión del PR |

## 9. Quality Gates comunes

Toda tarea cumple estos controles, además de los propios de su ficha.

| Gate | Control |
| --- | --- |
| QG-1 Código | `ruff check`, `ruff format --check`, `makemigrations --check` y `collectstatic` |
| QG-2 Seguridad | `check --deploy` con las variables de CI (solo `security.W021`). CSP sin excepciones y sin scripts nuevos de terceros. |
| QG-3 Pruebas | `pytest apps` y `pytest tests/e2e` en verde (5 anchos × 2 temas, axe sin violaciones graves) |
| QG-4 Contenido | Sin marcadores, cifras inventadas ni afirmaciones sin fuente. La voz es BLANDSKRON SpA en primera persona plural. |
| QG-5 Preservación | RQ-14 en verde y ninguna eliminación sin D-E1-09 |
| QG-6 Evidencia | El PR incluye capturas en claro y oscuro (390 y 1440 px), salidas de prueba y, cuando aplica, Lighthouse antes y después |

**Reversión común.** Cada tarea es un PR con merge commit. Para revertirla se usa `git revert -m 1 <merge>` sobre `develop`, se promueve a `main` y el usuario redespliega. Las migraciones de la etapa deben ser reversibles (`migrate <app> <anterior>`).
