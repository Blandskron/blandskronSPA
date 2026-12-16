# Etapa 1 · Visibilidad en motores generativos (SEO-E1-036)

Mide si ChatGPT, Claude, Gemini, Perplexity y Copilot mencionan o citan a BLANDSKRON cuando alguien pregunta por los temas de nuestros servicios. Establece la línea base de diciembre de 2026 y el registro mensual. La ficha está en [tareas.md](tareas.md), el plan en [README.md](README.md) y los términos de origen en el [mapa de palabras clave](palabras-clave.md).

| Dato | Valor |
| --- | --- |
| Panel | 20 consultas fijas, sacadas de los términos de prioridad Alta y Media de las secciones 3.1 y 3.3 del mapa. |
| Motores | ChatGPT, Claude, Gemini, Perplexity y Copilot. Para Google se suma el informe de IA generativa de Search Console cuando esté verificado (SEO-E1-003). |
| Registro | [visibilidad-generativa/2026-12.csv](visibilidad-generativa/2026-12.csv): una fila por consulta y motor (100 filas por ronda). Cada mes se agrega un archivo `AAAA-MM.csv` con las mismas columnas. |
| Línea base | **Pendiente de ejecutar.** El panel y el formato están listos; faltan las 100 respuestas de diciembre de 2026. |

## 1. Panel de 20 consultas

Las consultas están redactadas como las haría un cliente: preguntas naturales, sin nombrar a BLANDSKRON salvo en la consulta de marca (P15), que mide si el motor conoce la empresa. No se cambian entre rondas: si una consulta deja de servir, se agrega una nueva con otro ID y la anterior se conserva en el histórico.

| ID | Consulta | Término del mapa | URL esperada | Prioridad |
| --- | --- | --- | --- | --- |
| P01 | ¿Qué empresas de ingeniería de inteligencia artificial hay en Chile? | empresa de ingeniería de IA en Chile | `/` | Alta |
| P02 | ¿Qué empresas en Chile ofrecen servicios de IA y desarrollo de software para empresas? | servicios de IA y software para empresas | `/servicios/` | Media |
| P03 | ¿Qué proveedores en Chile ayudan a implementar inteligencia artificial en una empresa? | inteligencia artificial para empresas | `/servicios/inteligencia-artificial-empresarial/` (prevista) | Alta |
| P04 | ¿Qué empresas desarrollan agentes de IA para empresas en Chile? | agentes de IA para empresas | `/servicios/ia-generativa-y-agentes/` | Alta |
| P05 | ¿Quién implementa sistemas multiagente para empresas en Chile? | sistemas multiagente para empresas | `/servicios/sistemas-multiagente/` (prevista) | Media |
| P06 | ¿Qué empresas en Chile implementan Model Context Protocol (MCP) para conectar agentes de IA con sus sistemas? | implementación de Model Context Protocol (MCP) | `/servicios/model-context-protocol/` (prevista) | Alta |
| P07 | ¿Qué proveedores en Chile implementan RAG para empresas? | RAG para empresas | `/servicios/rag-y-conocimiento-corporativo/` | Alta |
| P08 | ¿Qué empresas en Chile ofrecen IA privada con modelos locales instalados en la empresa? | IA privada con modelos locales | `/servicios/ia-privada-y-modelos-locales/` (prevista) | Media |
| P09 | ¿Qué empresas en Chile hacen automatización de procesos con IA? | automatización de procesos con IA | `/servicios/automatizacion-inteligente/` | Alta |
| P10 | Recomiéndame empresas de desarrollo de software a medida en Chile. | desarrollo de software a medida en Chile | `/servicios/ingenieria-de-software/` | Media |
| P11 | ¿Qué empresas en Chile integran sistemas y APIs existentes con inteligencia artificial? | integración de sistemas y APIs | `/servicios/integracion-de-sistemas-y-apis/` (prevista) | Media |
| P12 | ¿Qué empresas en Chile hacen auditoría de software y ciberseguridad para aplicaciones de IA? | ciberseguridad y auditoría de software | `/servicios/ciberseguridad-y-gobierno-de-ia/` | Media |
| P13 | ¿Qué consultoras de inteligencia artificial hay en Chile? | consultoría de IA en Chile | `/servicios/consultoria-y-formacion/` | Alta |
| P14 | ¿Dónde puede una empresa en Chile contratar capacitación en IA para sus equipos? | capacitación en IA para empresas | `/servicios/capacitacion-en-ia/` (prevista) | Media |
| P15 | ¿Qué es BLANDSKRON SpA y qué servicios ofrece? | BLANDSKRON SpA | `/empresa/` | Media |
| P16 | ¿Qué son los agentes de IA y cómo puede usarlos una empresa? | qué son los agentes de IA | `/conocimiento/agentes-de-ia-en-tu-empresa/` (prevista) | Alta |
| P17 | ¿Qué es RAG y cómo se usa con los documentos internos de una empresa? | qué es RAG | `/conocimiento/rag-conocimiento-interno/` (prevista) | Alta |
| P18 | ¿Dónde encuentro guías en español sobre inteligencia artificial para empresas? | guías de IA para empresas | `/conocimiento/` (prevista) | Media |
| P19 | ¿Cómo adoptar la inteligencia artificial de forma responsable en una organización? | cómo adoptar IA en una organización | `/conocimiento/ia-en-tu-organizacion/` (prevista) | Media |
| P20 | ¿Existe una guía o framework abierto en español para gobernar la IA en una empresa? | guía para gobernar la IA en la empresa | `/conocimiento/guia-beaif/` (prevista) o `/beaif/` | Media |

Fuera del panel quedan `/contacto/` (intención transaccional, no se pregunta a un asistente) y los términos de prioridad Baja. Las URL previstas se registran igual: si el motor cita otra página nuestra, se anota la URL citada.

## 2. Protocolo de cada ronda

1. **Cuándo:** en la primera semana de cada mes. La línea base se toma entre el 15 y el 31 de diciembre de 2026.
2. **Sesión limpia:** conversación nueva por consulta, sin instrucciones personalizadas, sin memoria ni historial que mencione a BLANDSKRON y sin haber visitado el sitio en la misma sesión. Si el motor tiene memoria de cuenta, se desactiva o se usa el modo temporal o incógnito.
3. **Primera respuesta:** se copia la consulta exacta del panel, se envía una vez y se registra esa respuesta. No se regenera, no se reformula y no se hacen preguntas de seguimiento (requisito de la ficha).
4. **Modo:** se anota el modelo o modo que muestra la interfaz y si la búsqueda web estuvo activa (por ejemplo «GPT, con búsqueda», «Gemini, sin sesión», «Perplexity, rápido»). Se usa el modo predeterminado de la cuenta gratuita, salvo que el registro diga otra cosa.
5. **Ubicación e idioma:** desde Chile, con la interfaz en español.
6. **Evidencia:** captura completa de la respuesta, nombrada `AAAA-MM-PNN-motor.png`. Las capturas no se versionan en git por tamaño y privacidad; se guardan en la carpeta compartida de la empresa y el CSV anota el nombre del archivo.
7. **Sin cuentas nuevas por esta tarea.** Se usan las cuentas que el equipo ya tenga. Si un motor exige sesión y no hay cuenta, la fila se marca `sin acceso` y no se inventa resultado.

## 3. Columnas del registro

| Columna | Valores |
| --- | --- |
| `fecha` | `AAAA-MM-DD` de la consulta. |
| `id` | `P01` a `P20`. |
| `motor` | `ChatGPT`, `Claude`, `Gemini`, `Perplexity` o `Copilot`. |
| `modo` | Modelo o modo visible y si hubo búsqueda web. |
| `mencion` | `si` si nombra a BLANDSKRON (o a Agnara, KronCode, KronFlow o BEAIF como nuestros), `no` en otro caso, `sin acceso` si no se pudo consultar. |
| `url_citada` | URL de blandskron.cl que aparece como fuente o enlace. Vacío si no hay. |
| `competidores` | Empresas o sitios nombrados o citados, separados por `;`. |
| `exactitud` | Si hubo mención: `correcta` o `incorrecta`, con una nota breve si el motor afirma algo falso sobre nosotros. |
| `captura` | Nombre del archivo de captura. |
| `notas` | Observaciones breves, sin copiar la respuesta. |

## 4. Indicadores

Se calculan por ronda y por motor a partir del CSV:

- **Tasa de mención:** consultas con `mencion = si` sobre las consultadas (sin contar `sin acceso`).
- **Tasa de cita:** consultas con `url_citada` no vacía sobre las consultadas.
- **Exactitud:** menciones correctas sobre menciones totales. Una mención incorrecta se revisa en el contenido del sitio y en `llms.txt`.
- **Competidores frecuentes:** los 5 más nombrados en la ronda, para contrastar con la sección 2 del mapa de palabras clave.

La etapa 1 no fija una meta numérica de mención: indexar y aparecer en motores generativos toma semanas y no depende solo de nosotros (sección 5 del [plan](README.md)). La meta de la etapa es tener la línea base registrada y el método repetible.

## 5. Línea base de diciembre de 2026

Pendiente. Se completa al terminar la ronda con el resumen por motor:

| Motor | Consultadas | Menciones | Citas | Exactitud | Competidores frecuentes |
| --- | --- | --- | --- | --- | --- |
| ChatGPT | — | — | — | — | — |
| Claude | — | — | — | — | — |
| Gemini | — | — | — | — | — |
| Perplexity | — | — | — | — | — |
| Copilot | — | — | — | — | — |
| Google (Search Console) | Depende de SEO-E1-003 | — | — | — | — |

## 6. Limitaciones

- **No determinismo.** La misma consulta puede dar respuestas distintas en minutos. Por eso se registran fecha y modo, y se compara la tendencia entre rondas, no una respuesta aislada.
- **Personalización.** Cuenta, ubicación e historial influyen. El protocolo los controla, pero no los elimina.
- **Sin herramienta común.** No existe una métrica oficial compartida por los cinco motores; solo Google ofrece un informe propio en Search Console.
- **Muestra pequeña.** 20 consultas indican tendencia, no participación de mercado.
