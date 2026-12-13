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
