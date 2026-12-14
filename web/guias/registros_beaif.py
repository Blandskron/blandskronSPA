"""Definición de columnas de los registros REG de BEAIF.

Cada registro: propósito, responsable, actualización, uso y columnas (nombre, descripción, opciones).
Las opciones generan validaciones de lista en el XLSX: sin comas y en total menos de 255 caracteres.
"""

ESTADO = ("Abierto", "En curso", "Cerrado")
NIVEL = ("Bajo", "Medio", "Alto", "Crítico")

REGISTROS = {
    "REG-005": {
        "proposito": "Mantener en un solo lugar los riesgos de inteligencia artificial identificados, su "
        "evaluación, su tratamiento y su responsable.",
        "responsable": "Gestión de riesgos, con apoyo del comité de IA.",
        "actualizacion": "Cada vez que se evalúa una iniciativa (TPL-004) y en la revisión trimestral del "
        "comité.",
        "uso": "Registra un riesgo por fila. Usa la escala de probabilidad e impacto definida en el AI-008. "
        "Un riesgo aceptado debe indicar quién lo aceptó y hasta cuándo.",
        "columnas": (
            ("ID", "Identificador único del riesgo.", ()),
            ("Fecha de registro", "Fecha en que se identificó.", ()),
            ("Sistema o iniciativa", "Código y nombre según REG-001 o REG-007.", ()),
            ("Descripción", "Causa, evento y consecuencia en una frase.", ()),
            (
                "Categoría",
                "Tipo principal de riesgo.",
                (
                    "Estratégico",
                    "Ético",
                    "Legal",
                    "Seguridad",
                    "Privacidad",
                    "Datos",
                    "Operacional",
                    "Reputacional",
                    "Proveedor",
                ),
            ),
            ("Probabilidad", "Escala del AI-008.", ("1", "2", "3", "4", "5")),
            ("Impacto", "Escala del AI-008.", ("1", "2", "3", "4", "5")),
            ("Nivel inherente", "Resultado antes de controles.", NIVEL),
            ("Controles existentes", "Controles que ya operan.", ()),
            ("Tratamiento", "Decisión sobre el riesgo.", ("Mitigar", "Transferir", "Evitar", "Aceptar")),
            ("Acciones", "Medidas adicionales y plazo.", ()),
            ("Nivel residual", "Resultado esperado después de las acciones.", NIVEL),
            ("Dueño del riesgo", "Persona responsable de gestionarlo.", ()),
            ("Aceptado por", "Quien acepta el riesgo residual, si aplica.", ()),
            ("Próxima revisión", "Fecha de la siguiente revisión.", ()),
            ("Estado", "Situación actual.", ESTADO),
        ),
    },
    "REG-009": {
        "proposito": "Dejar trazabilidad de las decisiones y aprobaciones relevantes sobre inteligencia "
        "artificial: quién decidió, con qué información y bajo qué condiciones.",
        "responsable": "Secretaría del comité de IA.",
        "actualizacion": "Después de cada sesión del comité y de cada aprobación fuera de sesión.",
        "uso": "Registra una decisión por fila. Enlaza el respaldo (acta, TPL-019 o evaluación). "
        "Las condiciones de una aprobación se revisan en la fecha indicada.",
        "columnas": (
            ("ID", "Identificador único de la decisión.", ()),
            ("Fecha", "Fecha de la decisión.", ()),
            ("Sistema o iniciativa", "Código y nombre según REG-001 o REG-007.", ()),
            (
                "Tipo de decisión",
                "Clase de decisión.",
                ("Aprobación", "Rechazo", "Aprobación condicionada", "Suspensión", "Retiro", "Política"),
            ),
            ("Descripción", "Qué se decidió.", ()),
            (
                "Nivel de autorización",
                "Instancia según el AI-006.",
                ("Equipo", "Área", "Comité", "Dirección"),
            ),
            ("Decidió", "Persona o instancia que decidió.", ()),
            ("Información considerada", "Documentos y evaluaciones revisados.", ()),
            ("Condiciones", "Requisitos que acompañan la decisión.", ()),
            ("Respaldo", "Enlace al acta o al TPL-019.", ()),
            ("Fecha de revisión", "Cuándo se revisan las condiciones.", ()),
            ("Estado", "Situación actual.", ("Vigente", "Revisada", "Revocada")),
        ),
    },
    "REG-013": {
        "proposito": "Controlar las excepciones a las políticas de inteligencia artificial para que sean "
        "justificadas, temporales y visibles.",
        "responsable": "Cumplimiento, con aprobación del comité de IA.",
        "actualizacion": "Al aprobar, renovar o cerrar una excepción, y en la revisión mensual de "
        "vencimientos.",
        "uso": "Registra una excepción por fila. Toda excepción tiene plazo y medidas compensatorias. "
        "Al vencer, se renueva con una nueva solicitud o se cierra.",
        "columnas": (
            ("ID", "Identificador único de la excepción.", ()),
            ("Fecha de solicitud", "Fecha en que se pidió.", ()),
            ("Solicitante", "Persona y área que la solicita.", ()),
            ("Documento", "Código del documento exceptuado (AI-0xx).", ()),
            ("Requisito exceptuado", "Sección o regla que no se cumplirá.", ()),
            ("Motivo", "Por qué es necesaria.", ()),
            ("Alcance", "Sistemas, áreas o personas cubiertas.", ()),
            ("Medidas compensatorias", "Controles que reducen el riesgo mientras dure.", ()),
            ("Riesgo asociado", "ID del riesgo en REG-005, si existe.", ()),
            ("Aprobó", "Persona o instancia que aprobó.", ()),
            ("Fecha de inicio", "Desde cuándo rige.", ()),
            ("Fecha de vencimiento", "Hasta cuándo rige.", ()),
            ("Estado", "Situación actual.", ("Solicitada", "Aprobada", "Rechazada", "Vencida", "Cerrada")),
        ),
    },
    "REG-015": {
        "proposito": "Identificar las obligaciones legales, regulatorias y contractuales que aplican al uso "
        "de inteligencia artificial y seguir su cumplimiento.",
        "responsable": "Legal y cumplimiento.",
        "actualizacion": "Ante cada cambio normativo o contractual y en la revisión semestral de "
        "cumplimiento.",
        "uso": "Registra una obligación por fila con su fuente oficial. Este registro no reemplaza la "
        "asesoría legal: la interpretación de cada obligación la valida el área legal.",
        "columnas": (
            ("ID", "Identificador único de la obligación.", ()),
            ("Fuente", "Ley, reglamento, norma, contrato o compromiso.", ()),
            ("Jurisdicción", "País o región donde aplica.", ()),
            ("Artículo o cláusula", "Referencia precisa dentro de la fuente.", ()),
            ("Obligación", "Qué exige, en lenguaje simple.", ()),
            ("Tipo", "Naturaleza de la obligación.", ("Legal", "Regulatoria", "Contractual", "Voluntaria")),
            ("Sistemas afectados", "Códigos según REG-001.", ()),
            ("Responsable", "Persona que asegura el cumplimiento.", ()),
            ("Evidencia", "Cómo se demuestra el cumplimiento.", ()),
            ("Vigencia", "Fecha desde la que es exigible.", ()),
            ("Próxima revisión", "Fecha de la siguiente revisión.", ()),
            ("Estado", "Situación actual.", ("Cumple", "Cumple parcialmente", "No cumple", "En evaluación")),
        ),
    },
}

REGISTROS |= {
    "REG-001": {
        "proposito": "Saber qué sistemas de inteligencia artificial usa la organización, quién responde por "
        "cada uno, qué datos usan y con qué riesgo.",
        "responsable": "Liderazgo de IA, con los dueños de cada sistema.",
        "actualizacion": "Al aprobar, modificar o retirar un sistema, y en la conciliación trimestral con "
        "compras y accesos.",
        "uso": "Registra un sistema por fila, incluidas herramientas contratadas y desarrollos propios. "
        "La clase sigue los criterios del AI-006.",
        "columnas": (
            ("ID", "Identificador único del sistema.", ()),
            ("Nombre", "Nombre del sistema o herramienta.", ()),
            ("Finalidad", "Para qué se usa.", ()),
            ("Área", "Área usuaria principal.", ()),
            ("Dueño del sistema", "Persona responsable durante todo su ciclo de vida.", ()),
            ("Tipo", "Origen de la solución.", ("Herramienta contratada", "Desarrollo propio", "Mixto")),
            ("Modelos usados", "IDs del REG-002.", ()),
            ("Proveedores", "IDs del REG-004.", ()),
            ("Datos personales", "Si trata datos personales.", ("Sí", "No")),
            (
                "Clasificación de la información",
                "Nivel máximo según el AI-011.",
                ("Pública", "Interna", "Confidencial", "Restringida"),
            ),
            ("Clase de riesgo", "Según el AI-006.", ("Baja", "Media", "Alta")),
            (
                "Autonomía",
                "Si ejecuta acciones; los agentes van además en el REG-008.",
                ("Sin acciones", "Acciones con aprobación", "Acciones autónomas"),
            ),
            ("Usuarios", "Número aproximado de usuarios.", ()),
            ("Autorización", "ID de la decisión en el REG-009.", ()),
            ("Fecha de puesta en marcha", "Desde cuándo opera.", ()),
            ("Próxima revisión", "Fecha de la siguiente revisión.", ()),
            (
                "Estado",
                "Situación actual.",
                ("En evaluación", "Piloto", "En operación", "Suspendido", "Retirado"),
            ),
        ),
    },
    "REG-002": {
        "proposito": "Mantener la lista de modelos de IA autorizados, con su versión, sus usos permitidos y "
        "sus condiciones.",
        "responsable": "Arquitectura y plataforma de IA.",
        "actualizacion": "Al aprobar o retirar un modelo (TPL-008) y ante cambios de versión del proveedor.",
        "uso": "Registra una versión de modelo por fila. Las soluciones fijan la versión exacta (AI-015). "
        "Un modelo retirado se marca, no se borra.",
        "columnas": (
            ("ID", "Identificador único.", ()),
            ("Modelo", "Nombre del modelo.", ()),
            ("Versión exacta", "Identificador de versión fijado en la configuración.", ()),
            ("Proveedor", "ID del REG-004 o «propio».", ()),
            (
                "Tipo",
                "Tipo de modelo.",
                ("Lenguaje", "Multimodal", "Embeddings", "Clasificación", "Predictivo", "Otro"),
            ),
            ("Licencia", "Condiciones de uso del modelo.", ("Comercial", "Abierta", "Propia")),
            ("Despliegue", "Dónde se ejecuta.", ("Nube", "Local", "Híbrido")),
            ("Usos autorizados", "Tareas aprobadas.", ()),
            (
                "Clasificación máxima de datos",
                "Nivel de información que puede procesar.",
                ("Pública", "Interna", "Confidencial", "Restringida"),
            ),
            ("Evaluación", "Referencia al TPL-008.", ()),
            ("Fecha de aprobación", "Cuándo se autorizó.", ()),
            ("Fecha de retiro anunciada", "Si el proveedor la informó.", ()),
            ("Estado", "Situación actual.", ("Autorizado", "Restringido", "En evaluación", "Retirado")),
        ),
    },
    "REG-003": {
        "proposito": "Publicar las herramientas de IA que las personas pueden usar y bajo qué condiciones.",
        "responsable": "Liderazgo de IA, con seguridad de la información.",
        "actualizacion": "Al aprobar o retirar una herramienta y en la revisión mensual del catálogo.",
        "uso": "Este catálogo se comparte con toda la organización. Una herramienta que no está aquí no "
        "está autorizada (AI-005).",
        "columnas": (
            ("ID", "Identificador único.", ()),
            ("Herramienta", "Nombre comercial o interno.", ()),
            ("Proveedor", "ID del REG-004.", ()),
            ("Usos permitidos", "Para qué se puede usar.", ()),
            ("Usos no permitidos", "Restricciones explícitas.", ()),
            (
                "Clasificación máxima de datos",
                "Nivel de información que se puede ingresar.",
                ("Pública", "Interna", "Confidencial", "Restringida"),
            ),
            ("Datos personales", "Si se pueden ingresar.", ("Permitidos", "No permitidos")),
            ("Quiénes pueden usarla", "Áreas o perfiles autorizados.", ()),
            ("Cómo solicitar acceso", "Canal o procedimiento.", ()),
            ("Capacitación requerida", "Curso previo, si aplica.", ()),
            ("Fecha de aprobación", "Cuándo se autorizó.", ()),
            ("Estado", "Situación actual.", ("Autorizada", "Restringida", "En evaluación", "Retirada")),
        ),
    },
    "REG-004": {
        "proposito": "Registrar los proveedores de inteligencia artificial, su evaluación, sus contratos "
        "y su nivel de riesgo.",
        "responsable": "Compras, con seguridad, privacidad y legal.",
        "actualizacion": "Al contratar, renovar o terminar, y en la reevaluación anual (TPL-007).",
        "uso": "Registra un proveedor por fila. Un proveedor sin evaluación vigente no puede incorporarse a "
        "nuevos sistemas.",
        "columnas": (
            ("ID", "Identificador único.", ()),
            ("Proveedor", "Razón social.", ()),
            ("Servicios contratados", "Productos o servicios de IA.", ()),
            ("País de procesamiento", "Dónde trata los datos.", ()),
            ("Trata datos personales", "Si actúa como encargado (AI-010).", ("Sí", "No")),
            (
                "Uso de datos para entrenamiento",
                "Según contrato.",
                ("Excluido", "Autorizado", "Sin definir"),
            ),
            ("Evaluación", "Referencia al TPL-007 y puntaje.", ()),
            ("Nivel de riesgo", "Resultado de la evaluación.", ("Bajo", "Medio", "Alto")),
            ("Contrato vigente hasta", "Fecha de término o renovación.", ()),
            (
                "Cláusulas de IA",
                "Si el contrato cumple los requisitos mínimos (AI-014).",
                ("Completas", "Parciales", "Ausentes"),
            ),
            ("Responsable interno", "Persona que gestiona la relación.", ()),
            ("Próxima reevaluación", "Fecha.", ()),
            ("Estado", "Situación actual.", ("Activo", "En evaluación", "Suspendido", "Terminado")),
        ),
    },
    "REG-006": {
        "proposito": "Dejar constancia de cada incidente de IA, su gravedad, su tratamiento y sus acciones "
        "correctivas.",
        "responsable": "Coordinación de incidentes, con seguridad de la información.",
        "actualizacion": "Al detectar un incidente y en cada cambio de estado hasta su cierre.",
        "uso": "Registra un incidente por fila según el AI-012. Los de gravedad alta o crítica se cierran "
        "con un informe TPL-014.",
        "columnas": (
            ("ID", "Identificador único del incidente.", ()),
            ("Fecha de detección", "Fecha y hora.", ()),
            ("Sistema o agente", "ID del REG-001 o del REG-008.", ()),
            (
                "Tipo",
                "Según el AI-012.",
                ("Seguridad", "Privacidad", "Calidad", "Ético", "Agentes", "Disponibilidad"),
            ),
            ("Gravedad", "Según el AI-012.", ("Baja", "Media", "Alta", "Crítica")),
            ("Descripción", "Qué ocurrió.", ()),
            ("Cómo se detectó", "Fuente de detección.", ()),
            ("Afectados", "Personas, datos o sistemas.", ()),
            ("Contención", "Medidas aplicadas y fecha.", ()),
            ("Causa raíz", "Resultado de la investigación.", ()),
            ("Notificaciones", "A quién se informó y cuándo.", ()),
            ("Acciones correctivas", "Acciones, responsables y plazos.", ()),
            ("Informe", "Referencia al TPL-014.", ()),
            ("Fecha de cierre", "Cuándo se cerró.", ()),
            ("Estado", "Situación actual.", ("Abierto", "Contenido", "En investigación", "Cerrado")),
        ),
    },
    "REG-008": {
        "proposito": "Conocer cada agente y automatización con IA: qué puede hacer, con qué permisos, dentro "
        "de qué límites y quién responde.",
        "responsable": "Dueños de cada agente, con liderazgo de IA y seguridad.",
        "actualizacion": "Al aprobar o modificar un agente y en la conciliación trimestral.",
        "uso": "Registra un agente por fila según el AI-016. Un agente sin registro no opera.",
        "columnas": (
            ("ID", "Identificador único del agente.", ()),
            ("Nombre", "Nombre del agente o automatización.", ()),
            ("Sistema", "ID del REG-001 al que pertenece.", ()),
            ("Objetivo", "Qué tarea cumple.", ()),
            ("Dueño", "Persona responsable.", ()),
            (
                "Nivel de autonomía",
                "Según el AI-016.",
                ("1 Asistente", "2 Supervisado", "3 Acotado", "4 Autónomo"),
            ),
            ("Herramientas permitidas", "Lista explícita.", ()),
            ("Permisos de escritura", "Sistemas donde puede modificar.", ()),
            ("Identidad", "Cuenta con que actúa.", ("Usuario que invoca", "Identidad propia")),
            ("Acciones con aprobación humana", "Cuáles requieren confirmación.", ()),
            ("Límites de ejecución", "Pasos, tiempo y gasto máximos.", ()),
            ("Mecanismo de detención", "Cómo se detiene.", ()),
            ("Última prueba de detención", "Fecha.", ()),
            ("Autorización", "ID de la decisión en el REG-009.", ()),
            ("Estado", "Situación actual.", ("En evaluación", "En operación", "Suspendido", "Retirado")),
        ),
    },
}

REGISTROS |= {
    "REG-007": {
        "proposito": "Ver en un solo lugar todas las iniciativas de IA, su etapa, su prioridad, su dueño y "
        "su valor esperado.",
        "responsable": "Liderazgo de IA.",
        "actualizacion": "En cada punto de decisión del ciclo de vida (AI-018) y en la revisión mensual.",
        "uso": "Registra una iniciativa por fila desde que se aprueba su lienzo (TPL-001). Las iniciativas "
        "detenidas o retiradas se conservan con su estado.",
        "columnas": (
            ("ID", "Identificador único de la iniciativa.", ()),
            ("Nombre", "Nombre corto.", ()),
            ("Problema que resuelve", "Resumen del lienzo.", ()),
            ("Área", "Área dueña.", ()),
            ("Dueño de negocio", "Persona responsable del resultado.", ()),
            ("Objetivo estratégico", "Objetivo del AI-001 al que aporta.", ()),
            ("Puntaje de priorización", "Resultado según el AI-017.", ()),
            ("Clase de riesgo", "Según el AI-006.", ("Baja", "Media", "Alta")),
            (
                "Etapa",
                "Según el AI-018.",
                (
                    "Descubrimiento",
                    "Diseño",
                    "Experimentación",
                    "Prueba de concepto",
                    "Producto mínimo viable",
                    "Piloto",
                    "Validación",
                    "Producción",
                    "Escalamiento",
                    "Retiro",
                ),
            ),
            ("Presupuesto aprobado", "Monto y moneda.", ()),
            ("Valor esperado", "Beneficio y cómo se mide.", ()),
            ("Próximo punto de decisión", "Fecha.", ()),
            ("Última decisión", "ID en el REG-009.", ()),
            ("Sistema", "ID del REG-001 al llegar a producción.", ()),
            ("Estado", "Situación actual.", ("Activa", "En pausa", "Detenida", "Completada", "Retirada")),
        ),
    },
    "REG-010": {
        "proposito": "Saber quién recibió qué formación en IA, qué competencias acreditó y cuándo debe "
        "actualizarse.",
        "responsable": "Área de personas y formación.",
        "actualizacion": "Al terminar cada curso o evaluación y en la revisión mensual de accesos.",
        "uso": "Registra una formación por persona y por fila según el AI-022. Contiene datos personales: "
        "aplica la retención y el acceso restringido del AI-010.",
        "columnas": (
            ("ID", "Identificador único del registro.", ()),
            ("Persona", "Nombre o identificador interno.", ()),
            ("Área", "Área de la persona.", ()),
            (
                "Rol",
                "Rol para efectos de formación.",
                (
                    "Colaborador",
                    "Líder de área",
                    "Directivo",
                    "Equipo técnico",
                    "Control",
                    "AI Champion",
                ),
            ),
            ("Ruta", "Ruta de aprendizaje.", ("Base", "Usuario avanzado", "Ejecutiva", "Técnica", "Control")),
            ("Curso o actividad", "Nombre del curso, taller o práctica.", ()),
            ("Fecha de término", "Cuándo lo completó.", ()),
            ("Resultado", "Resultado de la evaluación.", ("Aprobado", "No aprobado", "Sin evaluación")),
            ("Compromiso de uso responsable", "Aceptación del AI-023.", ("Registrado", "Pendiente")),
            ("Habilita acceso a", "Herramientas del REG-003 que habilita.", ()),
            ("Próxima actualización", "Fecha del repaso o recertificación.", ()),
            ("Estado", "Situación actual.", ("Vigente", "Por vencer", "Vencido")),
        ),
    },
}

REGISTROS |= {
    "REG-011": {
        "proposito": "Reunir los indicadores de cada solución con su línea base, su meta y sus resultados en "
        "el tiempo.",
        "responsable": "Dueños de cada solución, con control de gestión.",
        "actualizacion": "Según la frecuencia de cada indicador (AI-025) y en la consolidación trimestral.",
        "uso": "Registra una medición por fila. Un indicador sin línea base no se reporta como resultado.",
        "columnas": (
            ("ID", "Identificador único de la medición.", ()),
            ("Solución", "ID del REG-001 o del REG-007.", ()),
            ("Indicador", "Nombre del indicador.", ()),
            (
                "Dimensión",
                "Según el AI-025.",
                (
                    "Productividad",
                    "Calidad",
                    "Adopción",
                    "Satisfacción",
                    "Eficiencia",
                    "Seguridad",
                    "Financiera",
                    "Impacto",
                ),
            ),
            ("Fórmula", "Cómo se calcula.", ()),
            ("Fuente de datos", "De dónde se obtiene.", ()),
            ("Línea base", "Valor inicial.", ()),
            ("Fecha de línea base", "Cuándo se midió.", ()),
            ("Meta", "Valor esperado.", ()),
            ("Período", "Período de la medición.", ()),
            ("Resultado", "Valor medido.", ()),
            ("Tendencia", "Respecto a la medición anterior.", ("Mejora", "Estable", "Empeora")),
            ("Responsable", "Quién mide.", ()),
            ("Comentarios", "Contexto o cambios de método.", ()),
        ),
    },
    "REG-012": {
        "proposito": "Seguir los hallazgos de auditoría y sus acciones correctivas hasta verificar "
        "su cierre.",
        "responsable": "Auditoría interna, con las áreas auditadas.",
        "actualizacion": "Al emitir cada informe de auditoría y en el seguimiento trimestral.",
        "uso": "Registra un hallazgo con su acción por fila según el AI-029. Solo auditoría puede marcar una "
        "acción como verificada.",
        "columnas": (
            ("ID", "Identificador único del hallazgo.", ()),
            ("Auditoría", "Nombre o referencia del informe.", ()),
            ("Fecha del informe", "Fecha de emisión.", ()),
            ("Tipo de auditoría", "Según el AI-029.", ("Técnica", "Operacional", "Ética", "Regulatoria")),
            ("Ámbito o sistema", "ID del REG-001 u otro ámbito.", ()),
            ("Hallazgo", "Diferencia entre lo esperado y lo observado.", ()),
            ("Nivel", "Gravedad.", ("Crítico", "Alto", "Medio", "Bajo")),
            ("Causa", "Causa raíz.", ()),
            ("Acción correctiva", "Acción acordada.", ()),
            ("Responsable", "Dueño de la acción.", ()),
            ("Plazo", "Fecha comprometida.", ()),
            ("Fecha de cierre", "Cuándo se completó.", ()),
            ("Estado", "Situación actual.", ("Abierta", "En curso", "Vencida", "Cerrada", "Verificada")),
        ),
    },
    "REG-014": {
        "proposito": "Dejar constancia de cada versión y cambio de las soluciones de IA en producción.",
        "responsable": "Dueños de cada solución, con operaciones de TI.",
        "actualizacion": "En cada cambio aplicado y en la conciliación mensual con producción.",
        "uso": "Registra un cambio por fila según el AI-030. Los cambios de emergencia se registran al "
        "aplicarlos y se revisan dentro de 72 horas.",
        "columnas": (
            ("ID", "Identificador único del cambio.", ()),
            ("Solución", "ID del REG-001.", ()),
            (
                "Objeto del cambio",
                "Qué cambia.",
                (
                    "Modelo",
                    "Proveedor",
                    "Instrucciones",
                    "Agente",
                    "Permisos",
                    "Integración",
                    "Conocimiento",
                    "Otro",
                ),
            ),
            ("Descripción", "Qué cambió y por qué.", ()),
            ("Versión anterior", "Identificador.", ()),
            ("Versión nueva", "Identificador.", ()),
            ("Clasificación", "Según el AI-030.", ("Estándar", "Menor", "Mayor", "Emergencia")),
            ("Validación", "Resultado de la evaluación antes y después.", ()),
            ("Aprobó", "Persona o instancia; ID en el REG-009 si es mayor.", ()),
            ("Fecha de aplicación", "Cuándo se aplicó.", ()),
            ("Reversión disponible", "Si se puede volver atrás.", ("Sí", "No")),
            ("Resultado", "Efecto observado tras el cambio.", ("Exitoso", "Con incidencias", "Revertido")),
        ),
    },
}
