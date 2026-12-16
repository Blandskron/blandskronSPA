# Etapa 1 · Visibilidad en motores generativos (SEO-E1-036)

Mide si ChatGPT, Claude, Gemini, Perplexity y Copilot mencionan o citan a BLANDSKRON cuando alguien pregunta por los temas de nuestros servicios. Establece la línea base de diciembre de 2026 y el registro mensual. La ficha está en [tareas.md](tareas.md), el plan en [README.md](README.md) y los términos de origen en el [mapa de palabras clave](palabras-clave.md).

| Dato | Valor |
| --- | --- |
| Panel | 20 consultas fijas, sacadas de los términos de prioridad Alta y Media de las secciones 3.1 y 3.3 del mapa. |
| Motores | ChatGPT, Claude, Gemini, Perplexity y Copilot. Para Google se suma el informe de IA generativa de Search Console cuando esté verificado (SEO-E1-003). |
| Registro | [visibilidad-generativa/2026-12.csv](visibilidad-generativa/2026-12.csv): una fila por consulta y motor (100 filas por ronda). Cada mes se agrega un archivo `AAAA-MM.csv` con las mismas columnas. |
| Línea base | **Parcial (15-12-2026).** ChatGPT y Gemini consultados (40 respuestas). Perplexity, Copilot y Claude pidieron iniciar sesión y quedan `sin acceso` hasta que alguien con cuenta complete esas 60 filas antes del 31-12-2026. |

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

Ronda del 15 de diciembre de 2026, ejecutada por el agente en el navegador integrado de la aplicación de escritorio de Claude, desde Santiago, sin sesión iniciada en ningún motor. Cada consulta se envió una vez, en una conversación nueva, y se registró la primera respuesta.

| Motor | Consultadas | Menciones | Citas a blandskron.cl | Exactitud | Competidores frecuentes |
| --- | --- | --- | --- | --- | --- |
| ChatGPT | 20 | 1 (P15) | 0 | 0 de 1 | MAS Analytics (7), Forcast (5), Penta Analytics, Acid Labs, SilocyData, Accenture, Bineural y Cercai (3) |
| Claude | Sin acceso | — | — | — | — |
| Gemini | 20 | 1 (P15) | 1 (P15) | 1 de 1 | Neuronet y Apollo.TI (6), EvoConsulting (4), Muze AI, Cercai y Grep (3) |
| Perplexity | Sin acceso | — | — | — | — |
| Copilot | Sin acceso | — | — | — | — |
| Google (Search Console) | Depende de SEO-E1-003 | — | — | — | — |

Lectura:

- **Sin presencia en consultas genéricas.** En las 19 consultas sin marca, ningún motor nombra a BLANDSKRON, Agnara, KronCode, KronFlow ni BEAIF. Tampoco en P06 (MCP) ni en P20 (framework abierto de gobernanza), donde tenemos respaldo propio.
- **La marca se confunde en ChatGPT.** En P15, ChatGPT no encuentra blandskron.cl: cita blandskron.com (sitio personal del fundador), describe «servicios técnicos e industriales» y propone como posible equivalente a Landskron SpA, una empresa de climatización con otro domicilio. Refuerza la necesidad de SEO-E1-010 (JSON-LD con `Organization`, `sameAs` y `founder`), SEO-E1-030 (coherencia NAP) y de que blandskron.com enlace a blandskron.cl como su empresa.
- **Gemini sí conoce el sitio.** En P15 resume bien los 8 servicios y los 4 modelos de trabajo citando blandskron.cl, aunque presenta KronDocs y KronFlow como código abierto, algo que D-E1-07 aún no confirma.
- **Competencia.** En las 40 respuestas, los más nombrados fueron MAS Analytics y Apollo.TI (8), Neuronet (7), Forcast y Cercai (6), y Acid Labs y Accenture (5). Varios coinciden con la lectura de mercado del [mapa de palabras clave](palabras-clave.md) (SilocyData, Acid Labs, Forcast).

Desvíos del protocolo en esta ronda:

- **Capturas.** No se guardaron capturas: el agente leyó cada respuesta con un script que extrae mención, enlaces y nombres destacados, y el CSV registra `no tomada`. Las conversaciones de ChatGPT y Gemini sin sesión no quedan guardadas.
- **Competidores.** Se anotan hasta 10 nombres destacados por respuesta, no la lista completa.
- **Motores sin acceso.** Perplexity, Copilot y Claude exigen iniciar sesión. Sus 60 filas se completan con una cuenta del equipo antes del 31-12-2026 y se actualiza esta tabla.

## 6. Limitaciones

- **No determinismo.** La misma consulta puede dar respuestas distintas en minutos. Por eso se registran fecha y modo, y se compara la tendencia entre rondas, no una respuesta aislada.
- **Personalización.** Cuenta, ubicación e historial influyen. El protocolo los controla, pero no los elimina.
- **Sin herramienta común.** No existe una métrica oficial compartida por los cinco motores; solo Google ofrece un informe propio en Search Console.
- **Muestra pequeña.** 20 consultas indican tendencia, no participación de mercado.
