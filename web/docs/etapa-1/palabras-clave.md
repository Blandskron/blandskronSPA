# Etapa 1 · Mapa de palabras clave y línea base competitiva (SEO-E1-005)

Asigna a cada URL indexable, actual o prevista, una intención y un término principal propio. Lo usan SEO-E1-009 (títulos y descripciones), 014 (H1 y propuesta de valor), 020 y 021 (servicios), 024 (proyectos), 031 a 034 (Knowledge Hub) y 036 (visibilidad generativa). La ficha está en [tareas.md](tareas.md) y el plan en [README.md](README.md).

| Dato | Valor |
| --- | --- |
| Fecha de consulta | 15 de diciembre de 2026 |
| Fuentes | Búsquedas web del agente (16 consultas en español, sin geolocalización), la [línea base](linea-base.md) y el contenido actual del sitio. Search Console aún no tiene datos (SEO-E1-003). |
| Volumen de búsqueda | **Sin dato** para todos los términos: no tenemos una herramienta de volumen con fuente verificable. La prioridad es cualitativa. |
| Control automático | `apps/core/tests/test_palabras_clave.py` exige un término principal único por URL y una fila por cada URL pública actual. |

## 1. Reglas del mapa

1. **Un término principal pertenece a una sola URL.** Los términos secundarios pueden repetirse solo si la intención es distinta y la fila lo explica.
2. **Intención antes que palabra.** Distinguimos cuatro intenciones: comercial (busca un proveedor), informativa (busca entender), navegacional (busca una marca o una página concreta) y transaccional (quiere contactar o descargar).
3. **Servicio y recurso no compiten.** Un servicio apunta a la intención comercial («agentes de IA para empresas») y su guía, a la informativa («qué son los agentes de IA»). BEAIF es un recurso abierto y apunta a «framework de gobernanza de IA»; el servicio de consultoría apunta a «consultoría de IA en Chile».
4. **Sin afirmaciones nuevas.** El mapa no agrega capacidades. «Open source» solo aparece en términos de proyectos con licencia verificada (D-E1-07); por eso KronFlow se describe como «CRM para WhatsApp con IA» hasta que 023 confirme su licencia.
5. **Inglés solo donde hay página en inglés.** KronCode, KronFlow y BEAIF tienen términos en inglés. El resto del sitio se posiciona en español para Chile.
6. **Las URL publicadas no cambian.** El mapa ajusta títulos, H1 y textos, no rutas. Las rutas nuevas son propuestas para las tareas que las crean y se pueden ajustar al implementarlas.

## 2. Lectura del mercado

Qué apareció al buscar los términos candidatos. Describimos el tipo de resultado y a quién se ve, sin copiar textos. Los resultados vienen del buscador del agente, no de Google Chile con ubicación; se contrastan con Search Console cuando exista.

| Término candidato | Quién ocupa hoy los resultados | Lectura |
| --- | --- | --- |
| agentes de IA para empresas | Prensa de negocios (DF, Ex-Ante, Portal Innova), blogs de formación (G-talent), contenidos de precios (Ecosistema Startup) y Microsoft | Hay mucho contenido informativo y pocos proveedores locales con página propia. Hay espacio para una página comercial con evidencia técnica. |
| desarrollo de software a medida Chile | Directorios (Clutch, GoodFirms, TechBehemoths) y empresas locales como ForEach, Kadev, Codelan y Agilesoft | Término muy disputado y dominado por directorios. Conviene estar en directorios con reseñas reales (D-E1-08) además de la página. |
| RAG para empresas | Coderhouse, columnas de Redimin, tesis universitarias y proveedores internacionales (Red Hat, Innowise, Ecosire) | No hay un proveedor chileno dominante. GraphRAG solo aparece en contexto académico. |
| Model Context Protocol (MCP) | Documentación de Google Cloud, Salesforce y Elastic, guías genéricas, Rootstack y un curso de Coderhouse | Ningún proveedor chileno de servicios MCP. Es la intención con menos competencia y con respaldo propio (Agnara). |
| IA privada y modelos locales | Columnas de Redimin, guías de proveedores (TrueFoundry, PromptQuorum) y Latam-GPT en prensa | Interés creciente por la privacidad de datos. La auditoría ya registró a SilocyData en esta intención. |
| automatización de procesos con IA | Prensa (ComputerWeekly, DF), Entel Empresas, RSM Chile y KPMG | Disputado por grandes marcas. Conviene diferenciarse con agentes gobernados y casos técnicos. |
| gobernanza de IA | PwC Chile, Deloitte Chile, IAPP, DF Lab y prensa de opinión | Lo ocupan las consultoras grandes. Un framework abierto como BEAIF es un ángulo distinto. |
| consultoría de inteligencia artificial Chile | PwC, McKinsey, el directorio Clutch y consultores independientes en LinkedIn | Mezcla de grandes firmas y directorios. La especialización técnica es el diferenciador. |
| capacitación en IA para empresas | Becas Corfo con la UDD, cursos SENCE, el CAI de la USACH y Buk | Lo ocupa la oferta pública y universitaria. Una página propia debe enfocarse en equipos técnicos y de negocio de una empresa concreta. |
| sistemas multiagente | SAP, Automation Anywhere, 24Horas y trabajos académicos | Sin proveedor local. El término es más técnico y tiene menos intención comercial. |
| integración de sistemas y APIs | Principalmente avisos de empleo y tesis | Intención mayoritariamente laboral. La página debe enfocarse en la integración de IA con sistemas existentes. |
| auditoría de software y ciberseguridad | HLB Chile, PwC, Deloitte, Yourdevs y Prey | Disputado por auditoras. Conviene acotarlo a seguridad de aplicaciones y de IA. |
| Forward Deployed Engineering | Solo avisos de empleo (Salesforce, Avalora One, Fintoc y ofertas remotas) | La intención es laboral, no comercial. La página nueva tiene bajo valor de búsqueda; su valor es explicar el modelo a clientes que ya nos conocen. |
| «Inteligencia Artificial Chile» | Estudios de mercado (CCS, SAP, Microsoft e IDC), PwC, RSM, Yourdevs y KPMG | Término genérico de mercado, sin un sitio exacto con ese nombre en los resultados. |
| 42Labs | Avisos de empleo: empresa de transformación digital para el sector financiero, con IA sobre AWS | No compite por los términos del mapa. |
| Forcast | Publicaciones en LinkedIn: IoT con visión por computador | No compite por los términos del mapa. |

Los términos «datos y analítica para empresas» y «cloud y DevOps para empresas» no se consultaron en esta ronda: son servicios que se conservan sin prioridad de posicionamiento en la etapa.

## 3. Matriz URL → intención → términos

Estado: **Actual** (responde hoy) o **Prevista** (ruta propuesta para la tarea indicada). Prioridad: **Alta** (meta de la etapa), **Media** o **Baja** (se cuida, pero no se empuja).

### 3.1 Portada, servicios y empresa

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/` | Actual | Comercial | empresa de ingeniería de IA en Chile | IA agéntica en Chile; agentes, RAG y automatización; servicios TI con IA | Alta |
| `/servicios/` | Actual | Comercial | servicios de IA y software para empresas | soluciones de IA para empresas; servicios TI | Media |
| `/servicios/inteligencia-artificial-empresarial/` | Prevista (021) | Comercial | inteligencia artificial para empresas | IA empresarial en Chile; adopción de IA en producción | Alta |
| `/servicios/ia-generativa-y-agentes/` | Actual | Comercial | agentes de IA para empresas | IA agéntica; desarrollo de agentes de IA; IA generativa para empresas | Alta |
| `/servicios/sistemas-multiagente/` | Prevista (021) | Comercial | sistemas multiagente para empresas | orquestación de agentes de IA | Media |
| `/servicios/model-context-protocol/` | Prevista (021) | Comercial | implementación de Model Context Protocol (MCP) | servidores MCP; integraciones MCP para agentes | Alta |
| `/servicios/rag-y-conocimiento-corporativo/` | Actual | Comercial | RAG para empresas | GraphRAG; gestión del conocimiento con IA; asistente sobre documentos internos | Alta |
| `/servicios/ia-privada-y-modelos-locales/` | Prevista (021) | Comercial | IA privada con modelos locales | LLM on-premise; IA local para empresas | Media |
| `/servicios/automatizacion-inteligente/` | Actual | Comercial | automatización de procesos con IA | automatización inteligente; flujos con agentes | Alta |
| `/servicios/ingenieria-de-software/` | Actual | Comercial | desarrollo de software a medida en Chile | ingeniería de software; software con IA integrada | Media |
| `/servicios/integracion-de-sistemas-y-apis/` | Prevista (021) | Comercial | integración de sistemas y APIs | microservicios; integración de IA con sistemas existentes | Media |
| `/servicios/datos-y-analitica/` | Actual | Comercial | datos y analítica para empresas | ingeniería de datos; analítica con IA | Baja |
| `/servicios/ciberseguridad-y-gobierno-de-ia/` | Actual | Comercial | ciberseguridad y auditoría de software | seguridad de aplicaciones de IA; revisión de seguridad de código | Media |
| `/servicios/cloud-y-devops/` | Actual | Comercial | cloud y DevOps para empresas | despliegue de IA en la nube; MLOps | Baja |
| `/servicios/consultoria-y-formacion/` | Actual | Comercial | consultoría de IA en Chile | gobernanza de IA para empresas; hoja de ruta de IA | Alta |
| `/servicios/capacitacion-en-ia/` | Prevista (021) | Comercial | capacitación en IA para empresas | formación en IA para equipos; talleres de IA generativa | Media |
| `/servicios/forward-deployed-engineering/` | Prevista (021) | Comercial | forward deployed engineering | ingenieros de IA en terreno con el cliente | Baja |
| `/empresa/` | Actual | Navegacional | BLANDSKRON SpA | empresa chilena de IA y software; quiénes somos | Media |
| `/cultura/` | Actual | Informativa | cultura de ingeniería y trabajo híbrido | trabajar en IA en Chile; modelo laboral | Baja |
| `/contacto/` | Actual | Transaccional | agendar reunión sobre proyectos de IA | contacto BLANDSKRON; cotizar proyecto de IA | Media |
| `/privacidad/` | Actual | Navegacional | política de privacidad de BLANDSKRON | Ley 21.719 | Baja |
| `/terminos/` | Actual | Navegacional | términos de uso de BLANDSKRON | condiciones del sitio | Baja |
| `/accesibilidad/` | Actual | Navegacional | declaración de accesibilidad de BLANDSKRON | WCAG 2.2 AA | Baja |

Notas de canibalización:

- La portada apunta a la empresa («empresa de ingeniería de IA en Chile») y la página pilar prevista, al tema («inteligencia artificial para empresas»). La portada enlaza a la pilar y la pilar a cada servicio de IA.
- `ia-generativa-y-agentes` se enfoca en agentes. Multiagente y MCP quedan en sus páginas y se enlazan entre sí.
- `consultoria-y-formacion` conserva su URL y se enfoca en consultoría y gobernanza; la formación pasa a `capacitacion-en-ia` (D-E1-01). Su H1 y su título deben dejar de prometer «formación» como término principal en SEO-E1-020.
- `ciberseguridad-y-gobierno-de-ia` cede «gobernanza de IA» a consultoría y a BEAIF, y se queda con seguridad y auditoría.

### 3.2 Tecnología propia y proyectos

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/tecnologia-propia/` | Actual | Informativa | tecnología propia de IA hecha en Chile | ecosistema Agnara y Kron; código público | Media |
| `/tecnologia-propia/agnara/` | Prevista (024) | Navegacional | Agnara, framework de agentes en Python | Agnara MCP; agentes con capacidades por HTTP y MCP | Alta |
| `/tecnologia-propia/krondocs/` | Prevista (024) | Navegacional | KronDocs, inteligencia documental con RAG | consulta de documentos con IA | Media |
| `/tecnologia-propia/kronshield/` | Prevista (024) | Navegacional | KronShield | herramienta de ciberseguridad | Baja |
| `/tecnologia-propia/kronforge/` | Prevista (024) | Navegacional | KronForge, herramientas para agentes | herramientas para agentes de IA | Media |
| `/tecnologia-propia/kronlearn/` | Prevista (024) | Navegacional | KronLearn, aprendizaje adaptativo | plataforma de aprendizaje con IA | Baja |
| `/tecnologia-propia/krondesignsystem/` | Prevista (024) | Navegacional | KronDesignSystem | sistema de diseño accesible | Baja |

KronCode, KronFlow y KronPlan tienen sección propia (`/kroncode`, `/kronflow` y `/kronplan`). SEO-E1-024 las enlaza desde el hub y no crea `/tecnologia-propia/kroncode/`, `/tecnologia-propia/kronflow/` ni `/tecnologia-propia/kronplan/`, para no duplicarlas.

### 3.3 Knowledge Hub

Rutas propuestas para SEO-E1-031 a 033. Las guías apuntan a la intención informativa y enlazan al servicio correspondiente, que conserva la comercial.

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/conocimiento/` | Prevista (031) | Informativa | guías de IA para empresas | artículos sobre agentes, RAG y gobernanza | Media |
| `/conocimiento/agentes-de-ia-en-tu-empresa/` | Prevista (032) | Informativa | qué son los agentes de IA | casos de uso de agentes de IA; cómo empezar con agentes | Alta |
| `/conocimiento/rag-conocimiento-interno/` | Prevista (032) | Informativa | qué es RAG | cómo funciona RAG; RAG con documentos internos | Alta |
| `/conocimiento/ia-en-tu-organizacion/` | Prevista (032) | Informativa | cómo adoptar IA en una organización | uso responsable de IA en el trabajo; mantenerse al día en IA | Media |
| `/conocimiento/guia-beaif/` | Prevista (033) | Informativa | guía para gobernar la IA en la empresa | primeros pasos con BEAIF | Media |

### 3.4 BEAIF en español

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/beaif/` | Actual | Informativa | framework de gobernanza de IA | marco abierto de IA empresarial; BEAIF; CC BY 4.0 | Alta |
| `/beaif/pilares/estrategia-y-liderazgo/` | Actual | Informativa | estrategia de IA empresarial | liderazgo en IA; caso de negocio de IA | Media |
| `/beaif/pilares/gobernanza-etica-y-cumplimiento/` | Actual | Informativa | ética y cumplimiento en IA | comité de IA; política de uso de IA | Media |
| `/beaif/pilares/seguridad-privacidad-y-datos/` | Actual | Informativa | seguridad y privacidad de datos en IA | Ley 21.719 e IA; clasificación de datos para IA | Media |
| `/beaif/pilares/arquitectura-y-tecnologia/` | Actual | Informativa | arquitectura de IA empresarial | arquitectura de referencia para agentes | Baja |
| `/beaif/pilares/implementacion-y-operacion/` | Actual | Informativa | implementación y operación de IA | de piloto a producción | Media |
| `/beaif/pilares/personas-cultura-y-adopcion/` | Actual | Informativa | adopción de IA en las personas | gestión del cambio con IA | Baja |
| `/beaif/pilares/medicion-impacto-y-valor/` | Actual | Informativa | medir el impacto de la IA | indicadores de valor de la IA | Media |
| `/beaif/pilares/auditoria-y-mejora-continua/` | Actual | Informativa | auditoría de sistemas de IA | mejora continua de la IA | Media |
| `/beaif/plantillas/` | Actual | Transaccional | plantillas de gobernanza de IA | descargar plantillas de IA | Media |
| `/beaif/registros/` | Actual | Transaccional | registro de sistemas de IA | inventario de IA; matriz de riesgos de IA | Media |
| `/beaif/ciclo/` | Actual | Informativa | ciclo de implementación de IA | etapas para implementar IA | Baja |
| `/beaif/estructura/` | Actual | Informativa | estructura de los documentos BEAIF | formato de las plantillas BEAIF | Baja |
| `/beaif/referencias/` | Actual | Informativa | normas y marcos de referencia de IA | ISO/IEC 42001; NIST AI RMF | Baja |

### 3.5 BEAIF en inglés

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/en/beaif/` | Actual | Informativa | open AI governance framework | enterprise AI framework; BEAIF | Media |
| `/en/beaif/pillars/strategy-and-leadership/` | Actual | Informativa | enterprise AI strategy | AI leadership | Baja |
| `/en/beaif/pillars/governance-ethics-and-compliance/` | Actual | Informativa | AI ethics and compliance | AI use policy | Baja |
| `/en/beaif/pillars/security-privacy-and-data/` | Actual | Informativa | AI data security and privacy | data classification for AI | Baja |
| `/en/beaif/pillars/architecture-and-technology/` | Actual | Informativa | enterprise AI architecture | reference architecture for agents | Baja |
| `/en/beaif/pillars/implementation-and-operations/` | Actual | Informativa | AI implementation and operations | from pilot to production | Baja |
| `/en/beaif/pillars/people-culture-and-adoption/` | Actual | Informativa | AI adoption and change management | AI culture | Baja |
| `/en/beaif/pillars/measurement-impact-and-value/` | Actual | Informativa | measuring AI impact | AI value metrics | Baja |
| `/en/beaif/pillars/audit-and-continuous-improvement/` | Actual | Informativa | AI system auditing | AI continuous improvement | Baja |
| `/en/beaif/templates/` | Actual | Transaccional | AI governance templates | download AI templates | Baja |
| `/en/beaif/registers/` | Actual | Transaccional | AI system register | AI inventory; AI risk register | Baja |
| `/en/beaif/cycle/` | Actual | Informativa | AI implementation cycle | AI rollout stages | Baja |
| `/en/beaif/structure/` | Actual | Informativa | BEAIF document structure | BEAIF template format | Baja |
| `/en/beaif/references/` | Actual | Informativa | AI standards and reference frameworks | ISO/IEC 42001; NIST AI RMF | Baja |

### 3.6 KronCode

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/kroncode` | Actual | Navegacional | KronCode, entorno de desarrollo con IA local | agente de código en tu equipo; elige tu modelo | Alta |
| `/kroncode/download` | Actual | Transaccional | descargar KronCode | instalador de KronCode | Media |
| `/kroncode/docs` | Actual | Informativa | documentación de KronCode | guía de uso de KronCode | Media |
| `/kroncode/changelog` | Actual | Informativa | versiones de KronCode | novedades de KronCode | Baja |
| `/kroncode/support` | Actual | Navegacional | soporte técnico de KronCode | reportar un problema en KronCode | Baja |
| `/kroncode/security` | Actual | Informativa | seguridad de KronCode | reportar una vulnerabilidad de KronCode | Baja |
| `/kroncode/terms` | Actual | Navegacional | términos de uso de KronCode | licencia de uso de KronCode | Baja |
| `/kroncode/privacy` | Actual | Navegacional | privacidad de KronCode | datos que procesa KronCode | Baja |
| `/en/kroncode` | Actual | Navegacional | KronCode local AI development environment | local-first coding agent; bring your own model | Media |
| `/en/kroncode/download` | Actual | Transaccional | download KronCode | KronCode installer | Baja |
| `/en/kroncode/docs` | Actual | Informativa | KronCode documentation | KronCode user guide | Baja |
| `/en/kroncode/changelog` | Actual | Informativa | KronCode release notes | KronCode updates | Baja |
| `/en/kroncode/support` | Actual | Navegacional | KronCode technical support | report a KronCode issue | Baja |
| `/en/kroncode/security` | Actual | Informativa | KronCode security | report a KronCode vulnerability | Baja |
| `/en/kroncode/terms` | Actual | Navegacional | KronCode terms of use | KronCode license terms | Baja |
| `/en/kroncode/privacy` | Actual | Navegacional | KronCode privacy policy | data processed by KronCode | Baja |

### 3.7 KronFlow

| URL | Estado | Intención | Término principal | Términos secundarios | Prioridad |
| --- | --- | --- | --- | --- | --- |
| `/kronflow` | Actual | Navegacional | KronFlow, CRM para WhatsApp con IA | agente de IA que propone respuestas; conversaciones y oportunidades | Alta |
| `/kronflow/download` | Actual | Transaccional | instalar KronFlow | requisitos de KronFlow | Media |
| `/kronflow/docs` | Actual | Informativa | documentación de KronFlow | guía de uso de KronFlow | Media |
| `/kronflow/changelog` | Actual | Informativa | versiones de KronFlow | novedades de KronFlow | Baja |
| `/kronflow/support` | Actual | Navegacional | soporte de KronFlow | reportar un problema en KronFlow | Baja |
| `/kronflow/security` | Actual | Informativa | seguridad de KronFlow | reportar una vulnerabilidad de KronFlow | Baja |
| `/kronflow/terms` | Actual | Navegacional | términos de uso de KronFlow | licencia de uso de KronFlow | Baja |
| `/kronflow/privacy` | Actual | Navegacional | privacidad de KronFlow | datos que procesa KronFlow | Baja |
| `/en/kronflow` | Actual | Navegacional | KronFlow WhatsApp CRM with AI | AI agent that drafts replies | Media |
| `/en/kronflow/download` | Actual | Transaccional | install KronFlow | KronFlow requirements | Baja |
| `/en/kronflow/docs` | Actual | Informativa | KronFlow documentation | KronFlow user guide | Baja |
| `/en/kronflow/changelog` | Actual | Informativa | KronFlow release notes | KronFlow updates | Baja |
| `/en/kronflow/support` | Actual | Navegacional | KronFlow support | report a KronFlow issue | Baja |
| `/en/kronflow/security` | Actual | Informativa | KronFlow security | report a KronFlow vulnerability | Baja |
| `/en/kronflow/terms` | Actual | Navegacional | KronFlow terms of use | KronFlow license terms | Baja |
| `/en/kronflow/privacy` | Actual | Navegacional | KronFlow privacy policy | data processed by KronFlow | Baja |
| `/kronplan` | Actual | Navegacional | KronPlan, planning poker open source | estimación ágil en tiempo real; votos privados hasta el reveal | Media |
| `/kronplan/download` | Actual | Transaccional | instalar KronPlan | requisitos de KronPlan | Baja |
| `/kronplan/docs` | Actual | Informativa | documentación de KronPlan | guía de uso de KronPlan | Baja |
| `/kronplan/changelog` | Actual | Informativa | versiones de KronPlan | novedades de KronPlan | Baja |
| `/kronplan/support` | Actual | Navegacional | soporte de KronPlan | reportar un problema en KronPlan | Baja |
| `/kronplan/security` | Actual | Informativa | seguridad de KronPlan | reportar una vulnerabilidad de KronPlan | Baja |
| `/kronplan/terms` | Actual | Navegacional | términos de uso de KronPlan | licencia de uso de KronPlan | Baja |
| `/kronplan/privacy` | Actual | Navegacional | privacidad de KronPlan | datos que procesa KronPlan | Baja |
| `/en/kronplan` | Actual | Navegacional | KronPlan open-source planning poker | real-time agile estimation | Baja |
| `/en/kronplan/download` | Actual | Transaccional | install KronPlan | KronPlan requirements | Baja |
| `/en/kronplan/docs` | Actual | Informativa | KronPlan documentation | KronPlan user guide | Baja |
| `/en/kronplan/changelog` | Actual | Informativa | KronPlan release notes | KronPlan updates | Baja |
| `/en/kronplan/support` | Actual | Navegacional | KronPlan support | report a KronPlan issue | Baja |
| `/en/kronplan/security` | Actual | Informativa | KronPlan security | report a KronPlan vulnerability | Baja |
| `/en/kronplan/terms` | Actual | Navegacional | KronPlan terms of use | KronPlan license terms | Baja |
| `/en/kronplan/privacy` | Actual | Navegacional | KronPlan privacy policy | data processed by KronPlan | Baja |

## 4. Qué cambia en cada tarea

| Tarea | Uso del mapa |
| --- | --- |
| SEO-E1-009 | El título de cada URL incluye su término principal. Las portadas en inglés de KronCode, KronFlow y BEAIF dejan de repetir el título en español, y las legales y de producto dejan de compartir H1 (hallazgo de la [línea base](linea-base.md)). |
| SEO-E1-014 | El H1 de la portada, empresa y los índices expresa su término principal sin perder la voz de marca. |
| SEO-E1-020 | Cada servicio actual ajusta título, H1 y bajada a su término principal. Consultoría deja «formación» como término secundario hasta que exista capacitación. |
| SEO-E1-021 | Las 7 páginas nuevas usan las rutas y los términos de la sección 3.1. Forward Deployed Engineering se publica sabiendo que su búsqueda es mayormente laboral. |
| SEO-E1-024 | Las páginas de proyecto usan las rutas de la sección 3.2. |
| SEO-E1-031 a 033 | Las guías usan las rutas de la sección 3.3 y apuntan a la intención informativa. |
| SEO-E1-036 | El panel de 20 consultas sale de los términos de prioridad Alta y Media de las secciones 3.1 y 3.3. |

## 5. Limitaciones y revisión

- **Sin volúmenes.** Ningún término tiene volumen de búsqueda con fuente. Cuando Search Console tenga 28 días de datos, se agregan impresiones y clics por término y se revisan las prioridades.
- **Resultados no geolocalizados.** Las búsquedas no se hicieron en Google Chile con ubicación, ni con sugerencias del buscador. Son una lectura del tipo de competidor, no una posición medida.
- **Rutas previstas.** Son propuestas. Si una tarea cambia una ruta antes de publicarla, actualiza esta matriz en el mismo PR.
- **Revisión.** El mapa se revisa al cerrar la etapa (SEO-E1-038) y después cada trimestre con los datos de Search Console.
