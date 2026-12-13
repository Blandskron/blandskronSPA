# BEAIF · mantenimiento

BLANDSKRON Enterprise AI Framework (BEAIF) vive en `/beaif/`. Publica 8 pilares, 32 documentos base (AI-001 a AI-032), 20 plantillas (TPL-001 a TPL-020) y 15 registros (REG-001 a REG-015), más la guía 00 del framework. Licencia CC BY 4.0.

| Escritorio, tema claro | Móvil, tema oscuro |
| --- | --- |
| ![Portada de BEAIF a 1440 px en tema claro](preview-light-1440.png) | ![Portada de BEAIF a 390 px en tema oscuro](preview-dark-390.png) |

El tablero y las decisiones están en el [roadmap](../roadmap-kroncode-beaif.md). Antes de cambiar algo, respeta [AGENTS.md](../../../AGENTS.md).

## Dónde está cada cosa

| Pieza | Ubicación |
| --- | --- |
| Catálogo: pilares, documentos, plantillas, registros y referencias | `apps/beaif/content.py` |
| Vistas y rutas | `apps/beaif/views.py`, `apps/beaif/urls.py` |
| Páginas | `templates/beaif/` (layout especial de `templates/especial/`) |
| Fuentes de documentos y plantillas | `guias/beaif/*.html` |
| Hojas compartidas | `guias/beaif/_adaptar.html`, `_cierre.html`, `_ficha.html`, `_firmas.html` |
| Columnas de los registros | `guias/registros_beaif.py` |
| Generador | `guias/generar.py`, `guias/exportar_docx.py`, `guias/exportar_xlsx.py` |
| Archivos publicados | `static/beaif/` (PDF, DOCX y XLSX versionados en git) |
| Pruebas | `apps/beaif/tests/test_beaif.py`, `tests/e2e/test_beaif.py` |

Las descargas aparecen en el sitio solo si el archivo existe en `static/beaif/`. Producción no genera nada: sirve los archivos ya versionados.

## Editar un documento o una plantilla

1. Edita la fuente en `guias/beaif/`. El nombre del archivo es el código y el título en minúsculas y sin tildes, por ejemplo `ai-020-estandar-de-operacion-y-monitoreo-de-ia.html`.
2. Cada hoja empieza con `<!-- hoja -->`. Usa solo las clases de `guias/guia.css`: `entrada`, `tarjetas`, `tarjeta`, `subtitulo`, `lista`, `lista revisar`, `pasos`, `nota`, `table`, `table.control`, `campos` y `campo`.
3. Los documentos AI terminan con `{% include "beaif/_cierre.html" with aprueba="..." rel="..." refs="..." revision="..." %}`. En `refs` escribe los nombres exactos de `REFERENCIAS`, separados por `|`.
4. Las plantillas TPL empiezan con `{% include "beaif/_ficha.html" with origen="..." %}` y terminan con `{% include "beaif/_firmas.html" %}`.
5. Cita solo códigos que existan en el catálogo. Lo verifica `test_codigos_citados_existen`.
6. Nunca publiques cifras inventadas ni marcadores `[...]` o `PENDIENTE`. Los espacios para completar usan la clase `campo`.

## Editar un registro

Cada registro se define en `guias/registros_beaif.py` con `proposito`, `responsable`, `actualizacion`, `uso` y `columnas`. Cada columna es `(nombre, descripción, opciones)`. Las opciones de lista no llevan comas y, juntas, no superan los límites de Excel; lo verifica `test_listas_de_registros_validas_para_excel`.

## Agregar un documento nuevo

1. Agrega el elemento en `apps/beaif/content.py` (`_doc`, `Plantilla` o `Registro`) con el siguiente código libre.
2. Crea su fuente en `guias/beaif/` o su definición en `guias/registros_beaif.py`.
3. Genera los archivos y actualiza las pruebas de conteo, como `test_framework_completo_publicado` y la tarjeta BEAIF de `templates/core/secciones/_insights.html`.

## Generar y revisar

Desde `web/`:

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py guias/generar.py beaif AI-020 TPL-013 REG-014
& $py guias/generar.py beaif
```

Sin códigos regenera todo BEAIF. El generador termina con error si el contenido de una hoja desborda la página. Si ocurre, divide la hoja con otro `<!-- hoja -->` o acorta el contenido. La última hoja lleva la banda de contacto, que ocupa espacio adicional.

Revisa al menos un PDF a ojo y comprueba que el DOCX abre en Word. Versiona la fuente y los archivos generados en el mismo commit.

## Publicar

Sigue el flujo `rama → develop → main` de AGENTS.md y la definición de hecho del roadmap. Llevar los cambios a producción requiere una solicitud explícita.
