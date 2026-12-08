# 05 · Contenido oficial (`blandskron-cl-landing-v2.html` + páginas interiores)

Textos oficiales para `apps/servicios/content.py` y las plantillas Django, extraídos de [`propuesta-landing-comercial/blandskron-cl-landing-v2.html`](../propuesta-landing-comercial/blandskron-cl-landing-v2.html) (`D-15`).

- Nunca se publican textos entre corchetes (`[...]`). La sección Casos se muestra únicamente cuando existen ≥ 2 casos reales publicados y autorizados en base de datos (`D-03`).

---

## 1. Portada (`/`)

**SEO**
- `<title>`: `Blandskron · Inteligencia artificial, automatización y servicios TI para empresas`
- Descripción: `BLANDSKRON SpA diseña, construye y opera agentes de IA, soluciones RAG, automatización inteligente y servicios TI para empresas en Chile.`

### 1.1 Barra utilitaria y cabecera
- Barra utilitaria: `Chile · Español` · `Trabaja con nosotros` (`#talento`) · `Fundador · blandskron.com` (externo) · `Contacto` (`#contacto` / `/contacto/`).
- Navegación principal: `Soluciones` · `IA agéntica` · `Industrias` · `Servicios TI` · `Plataformas` · `Casos` (solo visible si hay ≥ 2 casos publicados, `D-03`). En móvil suma `Insights`.
- CTA cabecera: **Agenda una reunión** → `#contacto` (en portada) o `/contacto/` (en páginas interiores).

### 1.2 Hero
- Ceja (`.eyebrow`): `Tecnología · Formación · Innovación`
- **H1:** `Inteligencia artificial que` `<span class="accent">funciona en el mundo real.</span>`
- Frases rotativas:
  1. `Agentes de IA que ejecutan tareas reales`
  2. `RAG sobre el conocimiento de tu empresa`
  3. `Automatización inteligente de punta a punta`
  4. `Servicios TI gestionados con niveles acordados`
- Entradilla: `Diseñamos, construimos y operamos agentes de IA, soluciones RAG sobre el conocimiento de tu empresa, automatización inteligente y servicios TI. Pasamos del piloto a la producción con seguridad, gobierno y resultados medibles.`
- Acciones: **Agenda una reunión** (`#contacto`) · **Explora soluciones** (`#soluciones`).
- Diagrama `Arquitectura de referencia · Agente + RAG` (etiqueta `Referencia`, pie `Observabilidad · Evaluación · Auditoría` · `Python · Agnara`):
  1. **Fuentes corporativas:** Documentos, ERP, CRM, correos y bases de datos
  2. **Indexación y permisos:** Embeddings, metadatos y control de acceso por rol
  3. **Recuperación aumentada (RAG):** Búsqueda híbrida y respuestas con fuentes citadas
  4. **Agente con herramientas:** Ejecuta acciones vía API y MCP, con aprobación humana
  5. **Resultado operativo:** Tareas resueltas, trazadas y medidas
- Hitos (`.proof`):
  - **8** · líneas de solución, de la estrategia a la operación
  - **7** · plataformas y frameworks propios: Agnara y el ecosistema Kron
  - **1.0.4** · versión de Agnara publicada en PyPI como código abierto
  - **CL** · Santiago de Chile, con cobertura remota nacional

### 1.3 Soluciones (`#soluciones`)
- Ceja: `Soluciones` · **H2:** `De la estrategia a la operación, en un solo equipo.`
- Entradilla: `Organizamos nuestra oferta por el problema que resuelve, no por la tecnología que usa. Cada solución se puede contratar por separado o combinarse en un programa de transformación.`
- 8 tarjetas (enlazan a `/servicios/<slug>/`, con CTA en detalle hacia `/contacto/?necesidad=<clave>`): ver §2.

### 1.4 IA agéntica (`#ia-agentica`)
- Ceja: `IA agéntica` · **H2:** `Agentes que conocen tu negocio y actúan con control.`
- Entradilla: `Un agente útil necesita tres cosas: acceso al conocimiento correcto, permiso para actuar sobre tus sistemas y reglas claras de supervisión. Las diseñamos juntas desde el primer día.`
- 3 pilares:
  1. `Conocimiento · RAG` · **Responde con tus datos.** (Ingesta de documentos, OCR y fuentes estructuradas · Búsqueda híbrida con respuestas citadas · Permisos heredados de tus sistemas)
  2. `Acción · Agentes` · **Ejecuta, no solo conversa.** (Herramientas conectadas por API y MCP · Flujos multi-paso con reintentos seguros · Aprobación humana en decisiones sensibles)
  3. `Control · Gobierno de IA` (destacado `.feature`) · **Medible y auditable.** (Evaluación con casos reales antes de producción · Registro de consultas, costos y decisiones · Tus datos no se usan para entrenar modelos)
- Ciclo de vida (`01`–`05`):
  1. **Descubrir:** Priorizamos casos de uso por impacto y factibilidad.
  2. **Prototipar:** Prueba de concepto con datos reales en semanas.
  3. **Evaluar:** Métricas de precisión, costo y riesgo acordadas contigo.
  4. **Escalar:** Integración, seguridad y despliegue a producción.
  5. **Operar:** Monitoreo, mejora continua y soporte gestionado.

### 1.5 Industrias (`#industrias`)
- Ceja: `Industrias` · **H2:** `Soluciones pensadas para tu sector.`
- Entradilla: `Cada industria tiene sus datos, sus regulaciones y sus cuellos de botella. Partimos de casos de uso probados y los adaptamos a tu operación.`
- 6 sectores con 4 casos de uso cada uno (textos exactos de `blandskron-cl-landing-v2.html` líneas 775–782): **Retail y consumo**, **Servicios financieros**, **Salud**, **Educación**, **Minería y energía** y **Sector público**. Enlace de cada panel: `Explorar casos de uso para tu empresa` → `#contacto`.

### 1.6 Prestación de servicios TI (`#modelos`)
- Ceja: `Prestación de servicios TI` · **H2:** `Elige cómo trabajamos juntos.`
- Entradilla: `Desde un proyecto acotado hasta la operación continua de tus plataformas. El modelo se ajusta a tu madurez tecnológica y a tu presupuesto.`
- 4 modelos:
  1. **Proyecto llave en mano:** Alcance, plazo y entregables definidos. Nos hacemos cargo del diseño, la construcción y la puesta en marcha. · *Ideal para:* Nuevas plataformas, pilotos de IA y automatizaciones puntuales.
  2. **Equipo dedicado:** Especialistas en IA, desarrollo y datos que se integran a tu equipo con tus herramientas y tu ritmo. · *Ideal para:* Roadmaps de producto y demanda continua de desarrollo.
  3. **Servicios gestionados:** Operamos, monitoreamos y mejoramos tus aplicaciones, agentes e infraestructura con niveles de servicio acordados. · *Ideal para:* Soporte, mantención evolutiva y operación de IA en producción.
  4. **Consultoría y formación:** Diagnóstico tecnológico, hoja de ruta de IA y programas de formación para equipos técnicos y de negocio. · *Ideal para:* Definir prioridades antes de invertir y preparar a tu gente.

### 1.7 Plataformas propias (`#plataformas`)
- Ceja: `Blandskron Lab · Plataformas propias` · **H2:** `Tecnología propia, abierta y probada.`
- Entradilla: `Nuestro laboratorio desarrolla frameworks y plataformas que aceleran cada proyecto. El código es público: puedes revisarlo antes de trabajar con nosotros.`
- En portada: **Agnara** (destacada `.brand-card`, `Publicado 1.0.4`), **KronDocs** (`Demo documentada`), **KronFlow** (`Community`), **KronShield** (`Piloto`) y **KronForge** (`Publicado 3.5.0`), más enlace a `/tecnologia-propia/` con el catálogo completo de 7 proyectos (sumando **KronLearn** y **KronPlan** desde `portfolio.py` del .com).

### 1.8 Casos (`#casos`) · condicional (`D-03`)
- Ceja: `Casos` · **H2:** `Del problema al resultado.`
- Entradilla: `Así abordamos los desafíos más frecuentes de nuestros clientes. Cada proyecto parte con una línea base y termina con indicadores acordados.`
- Solo se renderiza con ≥ 2 registros `Caso` publicados y autorizados por el cliente.

### 1.9 Confianza (`#confianza`) e Insights (`#insights`)
- **Confianza:** Ceja `Confianza` · **H2:** `Conocimiento certificado, prácticas verificables.` · Texto y enlace a `https://blandskron.com/credenciales/` + 8 certificaciones (`Generative AI`, `AI Governance`, `AgentOps`, `Prompt Engineering Foundation`, `Scrum Master · Scrum Advanced`, `Marco web Django`, `AWS Cloud Practitioner (ruta)`, `Azure AZ-900 (ruta)`) + banda de 12 tecnologías (`Python`, `Django`, `FastAPI`, `PostgreSQL`, `Docker`, `AWS`, `Azure`, `Model Context Protocol`, `React`, `Angular`, `Redis`, `WhatsApp Business API`).
- **Insights:** Ceja `Insights` · **H2:** `Ideas para liderar con IA.` · 3 tarjetas hacia `https://blandskron.com/blog/` (textos exactos de líneas 632–634 del v2).

### 1.10 Talento (`#talento`) y Principio Blandskron
- **Talento:** Ceja `Talento` · **H2:** `Construye el futuro de la IA aplicada con nosotros.` · CTA `Envíanos tu perfil` + 4 valores (`Aprendizaje continuo`, `Código abierto`, `Trabajo remoto`, `Impacto real`).
- **Banda Principio:** `Principio Blandskron` · `La buena tecnología no necesita impresionar. Necesita funcionar.` · CTA `Agenda una reunión`.

### 1.11 Contacto (`#contacto` y `/contacto/`)
- Ceja: `Hablemos` · **H2:** `Agenda una reunión con nuestro equipo.`
- Texto: `Cuéntanos tu desafío. En una primera reunión de 30 minutos revisamos tu caso, identificamos oportunidades de IA y automatización y te proponemos un siguiente paso concreto.`
- Lista lateral: `Correo` (`CONTACT_EMAIL_PUBLIC`), `WhatsApp` (si `BLANDSKRON_WHATSAPP` está configurado; mensaje precargado `Hola, quiero agendar una reunión con Blandskron.`) y `Oficina` (`Santiago, Chile`).

---

## 2. Las 8 soluciones (`/servicios/` y `/servicios/<slug>/`)

Cada solución mantiene su número (`01`–`08`), título, resumen y etiquetas de la portada v2, ampliados en su página de detalle con alcance, entregables, etapas de trabajo, preguntas frecuentes, migas de pan y CTA hacia `/contacto/?necesidad=<clave>`:

1. **01 · IA generativa y agentes** (`ia-generativa-y-agentes`, clave `agentes_ia`) — Tags: `Agentes`, `MCP`, `Copilotos`.
2. **02 · RAG y conocimiento corporativo** (`rag-y-conocimiento-corporativo`, clave `rag`) — Tags: `RAG`, `Búsqueda semántica`, `Embeddings`.
3. **03 · Automatización inteligente** (`automatizacion-inteligente`, clave `automatizacion`) — Tags: `Hiperautomatización`, `APIs`, `WhatsApp`.
4. **04 · Ingeniería de software** (`ingenieria-de-software`, clave `software`) — Tags: `Python`, `Django`, `FastAPI`.
5. **05 · Datos y analítica** (`datos-y-analitica`, clave `datos`) — Tags: `Data pipelines`, `PostgreSQL`, `BI`.
6. **06 · Ciberseguridad y gobierno de IA** (`ciberseguridad-y-gobierno-de-ia`, clave `ciberseguridad`) — Tags: `DevSecOps`, `AI Governance`, `Hardening`.
7. **07 · Cloud y DevOps** (`cloud-y-devops`, clave `servicios_ti`) — Tags: `AWS`, `Azure`, `Docker`.
8. **08 · Consultoría y formación** (`consultoria-y-formacion`, clave `consultoria`) — Tags: `Estrategia IA`, `Talleres`, `Upskilling`.

---

## 3. `/tecnologia-propia/` y `/empresa/`

- **`/tecnologia-propia/`:** `Blandskron Lab · Plataformas propias` con los 7 proyectos (**Agnara**, **KronDocs**, **KronFlow**, **KronShield**, **KronForge**, **KronLearn** y **KronPlan**), estados reales verificados y enlaces a GitHub / PyPI / `blandskron.com`.
- **`/empresa/`:** Presentación corporativa de **BLANDSKRON SpA**, modelos de trabajo, credenciales verificables, cultura/talento, principio de marca y enlace al fundador **Bastián Landskron** (`blandskron.com`).

---

## 4. Formulario de contacto, confirmación y correos

- Campos del formulario:
  - `nombre`: **Nombre y apellido** (obligatorio)
  - `correo`: **Correo corporativo** (obligatorio)
  - `empresa`: **Empresa** (opcional)
  - `cargo`: **Cargo** (opcional)
  - `telefono`: **Teléfono o WhatsApp** (opcional, en `/contacto/`)
  - `necesidad`: **¿Qué te interesa?** (chips: `Agentes de IA` · `RAG` · `Automatización` · `Software a medida` · `Datos y analítica` · `Ciberseguridad` · `Servicios TI` · `Consultoría`)
  - `mensaje`: **Cuéntanos tu desafío** (obligatorio, mín. 10 caracteres)
  - `consentimiento`: `Acepto que BLANDSKRON SpA use estos datos para responder mi solicitud, según su política de privacidad.` (obligatorio, con enlace a `/privacidad/`)
- Botón: **Solicitar reunión**
- `/contacto/gracias/` (`noindex`): **H1:** `Recibimos tu solicitud.` · Texto con el correo registrado y opción de WhatsApp si es urgente · Enlace `Volver al inicio`.
- Aviso si falla el SMTP (el lead queda guardado): `Recibimos tu solicitud, pero no pudimos enviarte el correo de confirmación. Nuestro equipo te contactará igualmente.`
- Correo de acuse: Asunto `[BLANDSKRON] Recibimos tu solicitud` · Cuerpo con saludo, área de interés y copia del mensaje.
- Correo interno de notificación: todos los campos, ruta de origen y enlace directo al registro en el admin.

---

## 5. Pie, errores y páginas legales

- **Pie (`.footer`):** Marca + 4 columnas (`Soluciones`, `Servicios TI`, `Empresa`, `Contacto`) + línea inferior `© {año} BLANDSKRON SpA. Todos los derechos reservados.` y enlaces a `Privacidad`, `Términos` y `Accesibilidad`.
- **Errores (`403`, `404`, `500`, `503`):**
  - **404:** H1 `No encontramos esta página.` · Texto `Puede que el enlace haya cambiado o que la dirección tenga un error.` · Acciones: Inicio · Soluciones · Contacto.
  - **500:** H1 `Ocurrió un problema en nuestro servidor.` · Texto `Intenta nuevamente en unos minutos o escríbenos a {correo}.` (sin consultar BD).
  - **403:** H1 `No tienes permiso para acceder a esta página.`
  - **503:** H1 `Sitio en mantenimiento.` · Texto `Estaremos de vuelta en breve.`
- **Páginas legales (`/privacidad/`, `/terminos/`, `/accesibilidad/`):**
  - Migradas desde `privacidad/index.html` y `terminos/index.html` del sitio actual, actualizando Privacidad con el formulario de contacto (`Lead`), campos tratados, finalidad comercial, consentimiento, conservación de 24 meses (`D-09`) y ejercicio de derechos; más declaración de Accesibilidad WCAG 2.2 AA.
