# Roadmap · BLANDSKRON.cl en Django

Plan para reconstruir el sitio comercial de **BLANDSKRON SpA** (blandskron.cl) en Django, con una marca y un sistema de diseño propios. Cuando termine, en este repositorio solo quedará el proyecto Django comercial.

> **Esta carpeta no se borra.** Las tareas de limpieza (BSK-090 y BSK-091) eliminan el sitio vanilla y el Django personal, pero `roadmap/` se conserva hasta cerrar la última tarjeta.

## Cómo usar este roadmap (para agentes)

1. Lee este README completo.
2. Abre [06-kanban.md](06-kanban.md) y toma **una** tarjeta de la columna *Listo para tomar*. Todas sus dependencias deben estar en *Hecho*.
3. Lee los documentos que la tarjeta cita en «Leer antes». No necesitas preguntar a nadie: si un dato falta, la tarjeta dice qué valor usar por defecto o te remite a una decisión de [07-decisiones.md](07-decisiones.md).
4. Mueve la tarjeta a *En curso* editando el tablero, haz el trabajo y verifica cada criterio de aceptación.
5. Pasa la tarjeta a *En revisión* con un resumen: archivos tocados, comandos ejecutados y su resultado.
6. Las tarjetas marcadas como **[DUEÑO]** las ejecuta o aprueba Bastián. Un agente puede prepararlas, pero no las cierra.

## Documentos

| Archivo | Contenido | Cuándo leerlo |
| --- | --- | --- |
| [01-analisis.md](01-analisis.md) | Diagnóstico de lo que existe: sitio vanilla .cl, Django personal .com y sitios publicados. | Antes de la primera tarea; en tareas de migración. |
| [02-marca.md](02-marca.md) | Posicionamiento, diferencia persona/empresa, voz, mensajes y los patrones que comparten ambos sitios. | Antes de escribir textos o tocar la identidad. |
| [03-design-system.md](03-design-system.md) | Sistema de diseño **Cota**: tokens, tipografía, retícula, componentes y lista de lo prohibido. | Antes de cualquier tarea de CSS o plantillas. |
| [04-arquitectura-django.md](04-arquitectura-django.md) | Estructura del proyecto, apps, rutas, modelos, seguridad, estáticos, pruebas y despliegue. | Antes de tareas de backend, plantillas o infraestructura. |
| [05-contenido.md](05-contenido.md) | Textos propuestos de cada página, listos para cargar. | Antes de tareas de páginas o SEO. |
| [06-kanban.md](06-kanban.md) | Tablero y tarjetas con pasos, entregables y criterios de aceptación. | Siempre. |
| [07-decisiones.md](07-decisiones.md) | Decisiones del dueño, con el valor que se usa mientras no responda. | Cuando una tarjeta cite una `D-xx`. |
| [PROMPT-AGENTE.md](PROMPT-AGENTE.md) | Instrucción inicial para el agente que implementa. | Al iniciar una sesión de agente. |
| [muestra-cota/](muestra-cota/project/Main.dc.html) | Código fuente de la maqueta visual aprobada ([ver lienzo](https://claude.ai/artifact/T61dVjge1Tv1drnC3gxPfM)). | Referencia visual en tareas de plantillas y CSS. |

## Resumen ejecutivo

- **Situación actual.** blandskron.cl es un sitio estático (HTML, CSS y TypeScript compilados con Vite), sin backend ni formulario: el contacto es un `mailto`. Su estética casi no se distingue de blandskron.com: violeta, fondo oscuro, brillos, órbitas, tarjetas tipo *bento* y rótulos en inglés con tipografía mono. Es el lenguaje visual que hoy se asocia a sitios generados con IA, y además confunde la marca personal con la empresa.
- **Objetivo.** Un sitio Django para blandskron.cl que convierta visitas en conversaciones comerciales calificadas. Debe tener una identidad propia y reconocible, y a la vez compartir con blandskron.com unos pocos patrones (símbolo, separador, tono) para que se entienda que vienen de la misma casa.
- **Concepto de marca.** *Software a medida, medido antes de construirlo.* El lenguaje visual toma el plano técnico: papel, tinta de grafito, cobre chileno, cotas, cajetines y hojas numeradas. El tema oscuro es un cianotipo (el «plano azul»). No usa degradados, brillos ni vidrio.
- **Arquitectura.** Django 6.0 y Python 3.13, igual que el .com, con cuatro apps pequeñas: `core`, `servicios`, `casos` y `contacto`. No hay paso de compilación con Node: CSS y JS nativos servidos con WhiteNoise. La CSP es estricta y no hay rastreadores por defecto.
- **Orden.** Resguardar lo existente → marca y sistema de diseño → base Django → componentes → páginas y contenido → contacto → SEO, accesibilidad y rendimiento → QA → despliegue (lo hace el dueño) → limpieza.

## Ruta crítica

```
BSK-001/002 (resguardo) ─┐
BSK-003/004 (insumos)  ──┼─> BSK-010..017 (sistema Cota) ─┐
BSK-020..025 (base)    ──┘                                 ├─> BSK-030..034 (plantillas) ─> BSK-040..050 (páginas)
                                                           │                                 └─> BSK-055..058 (contacto)
                                                           └─> BSK-060..063 (SEO/a11y/perf) ─> BSK-070..072 (QA)
                                                                ─> BSK-080..082 [DUEÑO] (despliegue) ─> BSK-090/091 (limpieza)
```

## Definición de «listo para tomar»

- Todas las dependencias están en *Hecho*.
- Las decisiones citadas tienen respuesta o un valor por defecto aplicable.
- Los archivos que hay que leer existen. Si la tarjeta copia código del .com, `blandskron-web-2026/` todavía debe estar en el árbol o haberse resguardado (BSK-001).

## Definición de «hecho» (aplica a toda tarjeta de código)

- `python manage.py check --deploy` sin errores, usando la configuración de producción de ejemplo.
- `python manage.py test` en verde y `ruff check .` sin errores.
- `python manage.py makemigrations --check --dry-run` no detecta cambios pendientes.
- Si la tarea toca estáticos, `python manage.py collectstatic --noinput` funciona y `staticfiles/` no entra al diff.
- No quedan referencias a archivos inexistentes ni textos `[PENDIENTE]` sin registrar en [07-decisiones.md](07-decisiones.md).
- La tarea no añade colores, tamaños ni radios fuera de los tokens de [03-design-system.md](03-design-system.md).
- Revisión visual a 320, 390, 768, 1024 y 1440 px en tema claro y oscuro, cuando hay cambios visuales.
- La tarjeta queda actualizada en el tablero con su resumen.
