# Roadmap · BLANDSKRON.cl en Django

Plan para reconstruir el sitio comercial de **BLANDSKRON SpA** (`blandskron.cl`) en Django siguiendo el diseño aprobado en [`propuesta-landing-comercial/blandskron-cl-landing-v2.html`](../propuesta-landing-comercial/blandskron-cl-landing-v2.html) (Manual de marca Blandskron v1.0). El repositorio ya contiene solo el proyecto Django comercial (`web/`) y este roadmap.

> **Esta carpeta no se borra.** La limpieza (BSK-090 y BSK-091) se adelantó el 2026-12-09 por instrucción del dueño: el sitio vanilla quedó en el tag `vanilla-final` (aún es lo que sirve producción hasta BSK-081) y la copia local de `blandskron-web-2026/` se eliminó. `roadmap/` se conserva hasta cerrar la última tarjeta.

## Cómo usar este roadmap (para agentes)

1. Lee este README completo.
2. Abre [06-kanban.md](06-kanban.md) y toma **una** tarjeta de la columna *Listo para tomar*. Todas sus dependencias deben estar en *Hecho*.
3. Lee los documentos que la tarjeta cita en «Leer». Si un dato falta, la tarjeta indica el valor por defecto o remite a [07-decisiones.md](07-decisiones.md).
4. Mueve la tarjeta a *En curso* editando el tablero, haz el trabajo y verifica cada criterio de aceptación.
5. Pasa la tarjeta a *En revisión*, haz commit en español y publica en `main` (según instrucción del dueño en `D-15`).
6. Las tarjetas marcadas como **[DUEÑO]** las ejecuta o aprueba Bastián. Un agente puede prepararlas, pero no las cierra.

## Documentos

| Archivo | Contenido | Cuándo leerlo |
| --- | --- | --- |
| [01-analisis.md](01-analisis.md) | Diagnóstico inicial (2026-12-08) del sitio vanilla .cl y del Django personal .com. **Documento histórico.** | Solo como contexto; las rutas que cita ya no existen en `main`. |
| [02-marca.md](02-marca.md) | Posicionamiento corporativo, diferencia persona/empresa, voz y convenciones. | Antes de redactar o adaptar textos de páginas interiores. |
| [03-design-system.md](03-design-system.md) | Sistema de diseño **Blandskron Corporativo v2** (Manual v1.0): tokens, tipografía, retícula, componentes, íconos y reglas de calidad. | Antes de cualquier tarea de CSS, JS o plantillas. |
| [04-arquitectura-django.md](04-arquitectura-django.md) | Estructura del proyecto, apps, rutas (8 soluciones), modelos, seguridad, estáticos, pruebas y despliegue. | Antes de tareas de backend, plantillas o infraestructura. |
| [05-contenido.md](05-contenido.md) | Textos oficiales de la portada v2 y de las páginas interiores. | Antes de tareas de contenido, páginas o SEO. |
| [06-kanban.md](06-kanban.md) | Tablero y tarjetas con pasos, entregables y criterios de aceptación. | Siempre. |
| [07-decisiones.md](07-decisiones.md) | Decisiones del dueño confirmadas y valores por defecto. | Siempre que una tarjeta cite una `D-xx`. |
| [`blandskron-cl-landing-v2.html`](../propuesta-landing-comercial/blandskron-cl-landing-v2.html) | **Referencia visual y estructural definitiva** aprobada por el dueño (`D-15`). | En todas las tareas de sistema visual, componentes y páginas. |

## Resumen ejecutivo

- **Objetivo.** Un sitio Django para `blandskron.cl` que presente la oferta corporativa de **BLANDSKRON SpA** (IA generativa y agentes, RAG, automatización inteligente, ingeniería de software, datos, ciberseguridad y gobierno de IA, cloud/DevOps y consultoría/formación) y convierta visitas en reuniones comerciales calificadas registradas en base de datos y notificadas por SMTP.
- **Identidad visual (`D-15`).** Basada en el Manual de marca Blandskron v1.0 plasmado en `blandskron-cl-landing-v2.html`: modo claro limpio (`#FFFFFF` / `#F6F6F8`) por defecto y modo oscuro (`#090909` / `#0E0E11`), acento púrpura corporativo (`#4A148C` / `#2E0B59`) y violeta (`#6D28D9` / `#7C3AED` / `#A78BFA`), tipografías autohospedadas **Manrope**, **Inter** e **IBM Plex Mono**, separador B compartido y componentes accesibles sin dependencias externas.
- **Arquitectura.** Django 6.0 y Python 3.13, igual que el .com, con cuatro apps enfocadas: `core`, `servicios`, `casos` y `contacto`. Sin compilación Node: CSS y JS nativos servidos con WhiteNoise, fuentes WOFF2 locales y CSP estricta sin `unsafe-inline`.

## Ruta crítica

```
BSK-001/002 [DUEÑO] (resguardo) ─┐
BSK-003/004 [DUEÑO] (insumos)  ──┼─> BSK-010..017 (sistema visual v2) ─┐
BSK-020..025 (base Django)     ──┘                                     ├─> BSK-030..034 (plantillas) ─> BSK-040..050 (páginas)
                                                                       │                                 └─> BSK-055..058 (contacto)
                                                                       └─> BSK-060..063 (SEO/a11y/perf) ─> BSK-070..072 (QA)
                                                                            ─> BSK-080..082 [DUEÑO] (despliegue)
BSK-090/091 (limpieza): adelantadas el 2026-12-09; el vanilla vive en el tag `vanilla-final`.
```

## Definición de «listo para tomar»

- Todas las dependencias están en *Hecho*.
- Las decisiones citadas tienen respuesta o un valor por defecto aplicable en [07-decisiones.md](07-decisiones.md).
- El archivo de referencia de diseño existe (`propuesta-landing-comercial/blandskron-cl-landing-v2.html`). La carpeta es **local y está en `.gitignore`**: el repositorio es público; nunca la agregues a git. El código del .com vive en `github.com/Blandskron/blandskron-web-2026` (BSK-001/091).

## Definición de «hecho» (aplica a toda tarjeta de código)

- `python manage.py check --deploy` sin errores, usando la configuración de producción de ejemplo.
- `python manage.py test` y `python -m pytest` en verde, y `python -m ruff check .` / `ruff format --check .` sin errores.
- `python manage.py makemigrations --check --dry-run` no detecta cambios pendientes.
- Si la tarea toca estáticos, `python manage.py collectstatic --noinput` funciona y `staticfiles/` no entra al diff.
- No quedan referencias a archivos inexistentes, estilos `style="..."` en línea ni marcadores entre corchetes (`[...]`) publicados.
- Ningún color hexadecimal literal fuera de `web/static/css/tokens.css`.
- Revisión visual a 320, 390, 768, 1024 y 1440 px en tema claro y oscuro cuando hay cambios visuales.
- La tarjeta queda actualizada en el tablero con su resumen y publicada en `main`.
