# 05 · Contenido: textos propuestos

Textos listos para cargar en `servicios/content.py` y en las plantillas. Siguen la voz de [02-marca.md](02-marca.md).

- `[PENDIENTE: …]` indica un dato que debe dar el dueño. Mientras falte, **se oculta el elemento** que lo contiene: no se publica el marcador ni se inventa un valor. Cada pendiente está en [07-decisiones.md](07-decisiones.md).
- `[REF]` marca plazos referenciales. La plantilla muestra debajo la nota «Plazos referenciales; se confirman en el diagnóstico.»
- Los textos de esta página son **propuestas**. Si el dueño cambia uno, se edita aquí primero y luego en el código.

---

## 1. Portada (`/`)

**SEO**
- `<title>`: `Desarrollo de software a medida en Chile | BLANDSKRON`
- Descripción (≤155 caracteres): `Software a medida, automatización e inteligencia artificial para empresas en Chile. Medimos el problema antes de construir. Agenda un diagnóstico.`

### 1.1 Hero

- Rótulo (Plex Mono): `BLANDSKRON SpA · Ingeniería de software · Santiago de Chile`
- **H1:** Software a medida, *medido* antes de construirlo.
  - «medido» va en `<em>` con Source Serif itálica.
- Entradilla: Desarrollamos sistemas, integraciones e inteligencia artificial para empresas que ya saben qué proceso les cuesta tiempo o dinero. Primero medimos ese problema. Después construimos lo justo para resolverlo, y te lo entregamos documentado.
- CTA primario: **Agenda un diagnóstico** → `/contacto/?necesidad=no_se`
- CTA secundario: **Revisa los servicios** → `#servicios`
- Cajetín:
  | Etiqueta | Valor |
  | --- | --- |
  | Razón social | BLANDSKRON SpA |
  | Rubro | Ingeniería de software |
  | Sede | Santiago de Chile |
  | Modalidad | Remota en todo Chile; presencial en la RM `[PENDIENTE: D-04]` |
  | Primera respuesta | En 2 días hábiles `[PENDIENTE: D-04]` |
  | Fundador | Bastián Landskron · blandskron.com (enlace externo) |
- Cota bajo el hero, de ancho completo: `alcance definido antes de escribir código`

### 1.2 Situaciones (Hoja 02)

- Rótulo: `Hoja 02 · Situaciones`
- **H2:** Si alguna de estas frases se dice en tu empresa, podemos ayudarte.
- Lista (cita y enlace al servicio):
  1. «Todos los días copiamos datos de una planilla a otro sistema.» → Automatización de procesos
  2. «Tenemos un sistema interno que nadie se atreve a tocar.» → Software a medida
  3. «Queremos usar IA con nuestros documentos, pero sin exponer información.» → Inteligencia artificial aplicada
  4. «Los clientes nos escriben por WhatsApp y por correo, y se nos pierden oportunidades.» → Automatización de procesos
  5. «Nos piden cumplir requisitos de seguridad y no sabemos por dónde empezar.» → Ciberseguridad aplicada
  6. «Antes de invertir, necesitamos una segunda opinión técnica.» → Consultoría y formación

### 1.3 Servicios (Hoja 03, `id="servicios"`)

- Rótulo: `Hoja 03 · Servicios`
- **H2:** Cinco servicios, un mismo método.
- Entradilla: Cada servicio parte por un diagnóstico y termina con algo que tu equipo puede usar, entender y mantener.
- Filas de índice: ver §2 (campos `numero`, `nombre`, `resumen` y `entregamos`).
- Enlace al final: **Ver todos los servicios** → `/servicios/`

### 1.4 Cómo trabajamos (Hoja 04)

- Rótulo: `Hoja 04 · Método`
- **H2:** Medir, diseñar, construir y dejar funcionando.
- Fases:
  | Nº | Fase | Texto | Cota `[REF]` |
  | --- | --- | --- | --- |
  | 01 | Diagnóstico | Conversamos con quienes hacen el trabajo, medimos el proceso y te entregamos un documento con alcance, riesgos y costo estimado. Si no conviene construir, te lo decimos. | 1 a 2 semanas |
  | 02 | Diseño | Definimos contigo la arquitectura, las pantallas clave y los criterios para dar cada parte por terminada. | 1 a 2 semanas |
  | 03 | Construcción | Trabajamos en ciclos cortos. Cada entrega se puede probar, no es una presentación. | Entregas cada 2 semanas |
  | 04 | Puesta en marcha | Instalamos, capacitamos a tu equipo, entregamos la documentación y acordamos cómo seguimos. | Según el proyecto |
- Nota bajo las fases: El código, la documentación y los accesos quedan a nombre de tu empresa. `[PENDIENTE: D-05]` (si D-05 no se confirma, se omite esta nota).
- Nota pequeña: Plazos referenciales; se confirman en el diagnóstico.

### 1.5 Principio

*(Bloque a ancho completo, con el separador B antes. Source Serif de 2,5 rem. Sin rótulo de hoja.)*

> La buena tecnología no necesita impresionar. Necesita funcionar.

Pie: — Principio de trabajo de BLANDSKRON *(sin guion largo en el código: usar `<figcaption>`)*.

### 1.6 Tecnología propia (Hoja 05)

- Rótulo: `Hoja 05 · Tecnología propia`
- **H2:** Lo que construimos cuando nadie nos lo encarga.
- Entradilla: Mantenemos proyectos propios y de código abierto. Son nuestro laboratorio: ahí probamos técnicas antes de llevarlas a un proyecto de cliente, y tú puedes revisar el código.
- Expedientes (datos de `landing/portfolio.py` del .com, reescritos en plural):
  | Proyecto | Rubro | Estado | Texto |
  | --- | --- | --- | --- |
  | Agnara | Framework Python | Publicado · 1.0.4 | Un framework para que aplicaciones web y agentes de IA usen la misma lógica de negocio, sin duplicarla. Publicado en PyPI. |
  | KronDocs | Inteligencia documental | Demo documentada | Búsqueda en documentos con respuestas asistidas por IA que citan sus fuentes. |
  | KronFlow | CRM y automatización | Candidato Community | Un CRM que reúne las conversaciones de WhatsApp, ordena oportunidades y usa IA para proponer respuestas que una persona aprueba. |
  | KronShield | Ciberseguridad defensiva | Piloto local | Herramientas para documentar autorizaciones, alcance y evidencias en revisiones de seguridad. |
- Enlaces: «Ver en GitHub» (externo) y «Ficha completa en blandskron.com» (externo, a `/proyectos/<slug>/` del .com).
- Enlace de sección: **Ver toda la tecnología propia** → `/tecnologia-propia/` (incluye también KronLearn, KronPlan y KronForge).

### 1.7 Casos (Hoja 06) · solo con 2 o más casos publicados (D-03)

- **H2:** Proyectos entregados.
- Expedientes desde el modelo `Caso`. Si la sección no aparece, la numeración de hojas se recalcula sola.

### 1.8 Empresa (Hoja 06 o 07)

- **H2:** Una empresa chilena de ingeniería, con nombre y apellido.
- Texto: BLANDSKRON SpA es una empresa de ingeniería de software con sede en Santiago. La fundó Bastián Landskron, ingeniero de software dedicado al desarrollo, la inteligencia artificial aplicada y la formación técnica. Trabajamos con un equipo reducido y sumamos especialistas cuando el proyecto lo necesita. `[PENDIENTE: D-04, confirmar modelo de equipo]`
- Enlace: **Conoce la trayectoria del fundador en blandskron.com** (externo).
- Cajetín: Razón social · RUT `[PENDIENTE: D-04]` · Inicio de actividades `[PENDIENTE: D-04]` · Sede.

### 1.9 Preguntas frecuentes (Hoja siguiente)

- **H2:** Preguntas antes de empezar.
1. **¿Cuánto cuesta un proyecto?** Depende del alcance, y por eso empezamos con un diagnóstico. Al terminarlo recibes un costo estimado y un plan por etapas, para decidir con datos. `[PENDIENTE: D-01, valor o rango del diagnóstico]`
2. **¿Trabajan con empresas fuera de Santiago?** Sí. Trabajamos en remoto con empresas de todo Chile y coordinamos visitas cuando el proyecto lo requiere.
3. **¿De quién es el código?** De tu empresa. Al cierre entregamos el repositorio, la documentación y los accesos. `[PENDIENTE: D-05]`
4. **¿Qué pasa después de la entrega?** Acordamos un plan de soporte según el uso del sistema: correcciones, mejoras o acompañamiento a tu equipo técnico.
5. **¿Mis datos se usan para entrenar modelos de IA?** No. Configuramos los servicios de IA para que no usen tus datos en entrenamiento y definimos qué información puede consultar cada asistente.
6. **¿Emiten factura?** Sí, BLANDSKRON SpA emite factura electrónica. `[PENDIENTE: D-04]`

### 1.10 Contacto (`id="contacto"`)

- **H2:** Cuéntanos qué proceso quieres mejorar.
- Texto: Con tres datos podemos empezar: qué hace hoy tu equipo, qué herramientas usa y qué resultado esperas. Respondemos en 2 días hábiles. `[PENDIENTE: D-04]`
- Formulario (§5) y, al costado, el cajetín de contacto: Correo · WhatsApp (si está configurado) · Santiago de Chile.

---

## 2. Servicios

Página de servicio: entrada → «Para quién es» → «Situaciones típicas» → «Qué entregamos» → «Cómo lo hacemos» → «Tecnologías» → «Preguntas» → CTA «Agenda un diagnóstico» (prefija `necesidad`).

### 01 · Software a medida · `software-a-medida`
- **title:** `Desarrollo de software a medida en Chile | BLANDSKRON`
- **description:** `Aplicaciones web, APIs y sistemas internos hechos alrededor de cómo trabaja tu equipo. Código y documentación de tu empresa.`
- **resumen:** Aplicaciones web, APIs y sistemas internos hechos alrededor de cómo trabaja tu equipo.
- **entregamos:** Sistema en producción · Código y documentación a nombre de tu empresa · Capacitación de uso
- **entrada:** Cuando una planilla o un sistema genérico ya no alcanza, construimos la herramienta que tu proceso necesita. La diseñamos para que tu equipo la pueda mantener, no para depender de nosotros.
- **para quién:** Empresas que hoy operan con planillas compartidas · Equipos con un sistema antiguo difícil de modificar · Negocios que necesitan un portal para clientes o proveedores.
- **situaciones:** Información duplicada en varias planillas · Un sistema que solo una persona entiende · Procesos que dependen de correos y recordatorios manuales.
- **cómo:** Diagnóstico del proceso → Diseño de pantallas y datos → Construcción en ciclos de 2 semanas → Puesta en marcha y capacitación.
- **tecnologías:** Python · Django · FastAPI · PostgreSQL · Docker
- **preguntas:** ¿Pueden continuar un sistema que hizo otro proveedor? Sí: primero revisamos el código y te decimos si conviene mejorarlo o reemplazar partes. · ¿Dónde queda alojado? En tu infraestructura o en un proveedor que elijas con nosotros, siempre a nombre de tu empresa.

### 02 · Inteligencia artificial aplicada · `inteligencia-artificial`
- **title:** `Inteligencia artificial para empresas en Chile | BLANDSKRON`
- **description:** `Asistentes que consultan los documentos y sistemas de tu empresa, con límites claros sobre qué pueden ver y hacer.`
- **resumen:** Asistentes que consultan tus documentos y sistemas, con límites claros sobre qué pueden ver y hacer.
- **entregamos:** Asistente evaluado con casos reales de tu proceso · Registro de consultas · Controles de acceso
- **entrada:** Usar IA en una empresa no es conectar un chat. Hay que decidir qué información puede consultar, qué acciones puede tomar y cuándo interviene una persona. Diseñamos esas reglas primero y medimos si el asistente responde bien antes de ponerlo en uso.
- **para quién:** Equipos que responden las mismas preguntas una y otra vez · Áreas con mucha documentación interna · Empresas que quieren usar IA sin exponer datos sensibles.
- **situaciones:** Manuales y procedimientos que nadie encuentra · Respuestas a clientes que dependen de una persona · Pruebas con IA que nunca pasaron a uso real.
- **cómo:** Selección de fuentes y permisos → Prototipo con casos reales → Evaluación con tu equipo → Puesta en uso con registro y supervisión.
- **tecnologías:** Recuperación sobre documentos (RAG) · Agentes con herramientas (MCP) · Agnara · Evaluación de respuestas
- **preguntas:** ¿Qué modelo usan? El que mejor cumpla tus requisitos de calidad, costo y privacidad; lo decidimos en el diagnóstico. · ¿La IA puede equivocarse? Sí. Por eso medimos su precisión con ejemplos reales y definimos qué respuestas requieren revisión humana.

### 03 · Automatización de procesos · `automatizacion-de-procesos`
- **title:** `Automatización de procesos e integraciones | BLANDSKRON`
- **description:** `Conectamos tus herramientas para que los datos viajen solos, con registro de cada paso y alertas cuando algo falla.`
- **resumen:** Conectamos tus herramientas para que los datos viajen solos y quede registro de cada paso.
- **entregamos:** Flujos documentados · Alertas cuando algo falla · Reintentos sin registros duplicados
- **entrada:** Muchas horas se van en copiar información de un sistema a otro. Conectamos tus herramientas mediante sus APIs para que ese traspaso ocurra solo, quede registrado y avise cuando algo no funciona.
- **para quién:** Equipos administrativos y de operaciones · Áreas comerciales que atienden por varios canales · Empresas con varios sistemas que no se comunican.
- **situaciones:** Digitación repetida de pedidos, facturas o inventario · Conversaciones de clientes repartidas entre WhatsApp y correo · Reportes que se arman a mano cada semana.
- **cómo:** Mapa del proceso y sus excepciones → Diseño del flujo y de lo que debe quedar registrado → Implementación y pruebas con datos reales → Monitoreo inicial.
- **tecnologías:** APIs REST · Webhooks · Colas y tareas programadas · WhatsApp Business API · KronFlow
- **preguntas:** ¿Qué pasa si un sistema se cae? El flujo reintenta sin duplicar acciones y avisa a la persona responsable. · ¿Funciona con nuestro ERP? Si tiene API o exportación de datos, casi siempre sí; lo confirmamos en el diagnóstico.

### 04 · Ciberseguridad aplicada · `ciberseguridad`
- **title:** `Ciberseguridad aplicada al software | BLANDSKRON`
- **description:** `Revisamos y reforzamos la seguridad de tus aplicaciones y datos, priorizando por impacto. Informe claro y correcciones implementadas.`
- **resumen:** Revisamos y reforzamos la seguridad de tus aplicaciones y datos, priorizando por impacto.
- **entregamos:** Informe priorizado · Correcciones implementadas · Guía práctica para tu equipo
- **entrada:** Revisamos qué datos y sistemas hay que proteger, quién accede a ellos y cómo comprobar que los controles funcionan. Te entregamos una lista priorizada por impacto y te ayudamos a implementarla.
- **para quién:** Empresas que manejan datos personales de clientes · Equipos que publican aplicaciones web · Organizaciones que deben responder a requisitos de clientes o de la normativa.
- **situaciones:** No se sabe quién tiene acceso a qué · Una aplicación web que nunca se revisó · Dudas sobre las nuevas obligaciones de protección de datos personales `[PENDIENTE: D-10, validar mención a la Ley 21.719]`.
- **cómo:** Inventario de activos y datos → Revisión de configuración y código → Informe priorizado → Implementación de correcciones y verificación.
- **tecnologías:** Desarrollo seguro · Hardening de servidores · Gestión de accesos · KronShield
- **preguntas:** ¿Hacen pruebas de penetración? Hacemos revisiones defensivas con autorización escrita y alcance acordado. · ¿Esto reemplaza una asesoría legal? No. Cubrimos la parte técnica y trabajamos junto a tu asesoría legal cuando corresponde.

### 05 · Consultoría y formación · `consultoria-y-formacion`
- **title:** `Consultoría tecnológica y formación de equipos | BLANDSKRON`
- **description:** `Acompañamiento en decisiones técnicas y talleres prácticos para equipos, con ejercicios sobre su propio trabajo.`
- **resumen:** Te acompañamos en decisiones técnicas y capacitamos a tu equipo con ejercicios sobre su propio trabajo.
- **entregamos:** Recomendación escrita · Talleres prácticos · Material reutilizable
- **entrada:** Antes de una inversión grande conviene una segunda opinión. Revisamos la decisión contigo y la dejamos por escrito. Si tu equipo necesita aprender una tecnología, armamos talleres con ejercicios sobre sus propios problemas.
- **para quién:** Gerencias que deben elegir entre proveedores o tecnologías · Equipos técnicos que adoptan Python, IA o prácticas de seguridad · Instituciones que buscan formación aplicada.
- **situaciones:** Propuestas de proveedores difíciles de comparar · Un equipo que debe adoptar IA sin experiencia previa · Proyectos detenidos por decisiones técnicas pendientes.
- **cómo:** Entrevista y revisión de antecedentes → Análisis de alternativas → Recomendación escrita o diseño del taller → Sesión de cierre.
- **tecnologías:** Python · Arquitectura de software · IA aplicada · DevOps · Seguridad
- **preguntas:** ¿Los talleres son presenciales? Pueden ser presenciales en la RM o remotos. · ¿Entregan material? Sí, el material y los ejercicios quedan para tu equipo.

---

## 3. `/tecnologia-propia/`

- **title:** `Tecnología propia y código abierto | BLANDSKRON`
- **H1:** Tecnología propia.
- Entrada: igual que §1.6.
- Expedientes de los 7 proyectos (Agnara, KronDocs, KronFlow, KronShield, KronLearn, KronPlan y KronForge) con datos de `portfolio.py` del .com reescritos en plural. Estados tal como figuran en ese archivo: «En desarrollo», «Historial · 1.0.1», etc. Para KronForge, el estado sale de `portfolio.py` al momento de la tarea.

## 4. `/empresa/`

- **title:** `Sobre BLANDSKRON SpA | Empresa chilena de ingeniería de software`
- **H1:** BLANDSKRON SpA.
- Secciones: Quiénes somos (§1.8 ampliado) · Cómo trabajamos (resumen de fases y enlace a la portada) · Principios (4 ítems: «Medimos antes de construir», «Lo que construimos es tuyo», «Elegimos tecnología por el problema», «Dejamos el sistema funcionando») · Datos de la empresa (cajetín) · Fundador (enlace a blandskron.com).

## 5. Contacto (`/contacto/` y sección de portada)

| Campo | Etiqueta | Ayuda | Tipo |
| --- | --- | --- | --- |
| nombre | Nombre | — | texto, obligatorio |
| correo | Correo | Te responderemos a esta dirección. | email, obligatorio |
| empresa | Empresa | Opcional. | texto |
| telefono | Teléfono o WhatsApp | Opcional. Formato +56 9 1234 5678. | tel |
| necesidad | ¿Qué necesitas? | — | casillas segmentadas: Software a medida · Inteligencia artificial · Automatización · Ciberseguridad · Consultoría o formación · Aún no lo sé |
| etapa | ¿En qué punto estás? | Opcional. | radios: Es una idea · Tengo un sistema que no funciona bien · Quiero hacer crecer algo que ya funciona |
| plazo | ¿Para cuándo? | Opcional. | select: Este mes · Este trimestre · Estoy explorando |
| mensaje | Cuéntanos el proceso | Qué hace hoy tu equipo, qué herramientas usa y qué resultado esperas. | textarea, mínimo 20 caracteres |
| consentimiento | He leído la [política de privacidad](/privacidad/) y acepto que BLANDSKRON SpA use estos datos para responder mi consulta. | — | checkbox, obligatorio |

- Botón: **Enviar consulta**
- Error general: `Revisa los campos marcados. Hay {n} por corregir.`
- `/contacto/gracias/`: **H1:** Recibimos tu consulta. · Texto: Te escribiremos a {correo} en un máximo de 2 días hábiles `[PENDIENTE: D-04]`. Si es urgente, escríbenos por WhatsApp. · Enlace: Volver al inicio.
- Mensaje si falla el SMTP (el lead queda guardado igual): Recibimos tu consulta, pero no pudimos enviarte el correo de confirmación. Te responderemos igualmente.
- Correo de acuse. **Asunto:** `[BLANDSKRON] Recibimos tu consulta` · **Cuerpo:** Hola {nombre}: Recibimos tu consulta sobre {necesidad}. La revisaremos y te responderemos en un máximo de 2 días hábiles. Este es tu mensaje: {mensaje}. BLANDSKRON SpA · blandskron.cl
- Correo de notificación (texto plano): todos los campos, el origen y un enlace al admin del lead.
- Mensaje precargado de WhatsApp: `Hola, vengo de blandskron.cl y quiero conversar sobre un proyecto.`

## 6. Pie

- Frase: Ingeniería de software para empresas en Chile.
- Columnas: Navegación (Servicios, Método, Tecnología propia, Empresa, Contacto) · Servicios (5 enlaces) · Contacto (correo, WhatsApp, Santiago de Chile) · Legal (Privacidad, Términos, Accesibilidad).
- Línea final: `© {año} BLANDSKRON SpA · Santiago de Chile · Fundada por Bastián Landskron · blandskron.com`

## 7. Errores

- **404:** H1 «Esta página no está en el plano.» Texto: «Puede que la dirección haya cambiado.» Enlaces: Inicio · Servicios · Contacto.
- **500:** H1 «Algo falló de nuestro lado.» Texto: «Ya quedó registrado. Intenta de nuevo en unos minutos o escríbenos a {correo}.»
- **403:** H1 «No tienes acceso a esta página.»
- **503:** H1 «Estamos haciendo mantenimiento.» Texto: «Volvemos en breve.»

## 8. Páginas legales

Se migran desde `privacidad/index.html` y `terminos/index.html` del sitio vanilla (texto aprobado, `legalApproved: true`), con estos cambios obligatorios:

- **Privacidad:** agregar el formulario de contacto como canal de recolección, los campos que se tratan (§5), la finalidad (responder la consulta y hacer seguimiento comercial), la base de licitud (consentimiento), el plazo de conservación (D-09), los derechos del titular y cómo ejercerlos, y la referencia a la normativa vigente (D-10). Fecha de actualización y `version_politica`.
- **Términos:** sin cambios de fondo; actualizar URLs y fecha.
- **Accesibilidad (nueva):** compromiso con WCAG 2.2 AA, fecha de la última evaluación, limitaciones conocidas y canal de contacto. Basarse en la página equivalente del .com (`templates/landing/legal/accessibility.html`), reescrita en plural.
