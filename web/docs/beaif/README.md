# BEAIF · mantenimiento y decisiones

BLANDSKRON Enterprise AI Framework (BEAIF) vive en `/beaif/` y, en inglés, en `/en/beaif/`. Publica:

- 8 pilares y 32 documentos base (AI-001 a AI-032);
- 20 plantillas (TPL-001 a TPL-020) y 15 registros (REG-001 a REG-015);
- la guía 00 del framework, en español y en inglés.

Todo se publica bajo licencia CC BY 4.0. El programa de trabajo terminó el 13 de diciembre de 2026, en siete ciclos (PR #6 a #13 hacia `develop`). Este archivo reemplaza al tablero de ciclos: guarda las decisiones vigentes y explica cómo mantener el framework. Antes de cambiar algo, respeta [AGENTS.md](../../../AGENTS.md).

| Escritorio, tema claro | Móvil, tema oscuro |
| --- | --- |
| ![Portada de BEAIF a 1440 px en tema claro](preview-light-1440.png) | ![Portada de BEAIF a 390 px en tema oscuro](preview-dark-390.png) |

## Decisiones vigentes

Todas las decisiones son del usuario y se tomaron el 13 de diciembre de 2026.

| Código | Decisión |
| --- | --- |
| D-02 | Ruta `/beaif/` con barra final. Título «BLANDSKRON Enterprise AI Framework» y eyebrow «Liderazgo en IA · BEAIF». No usamos «AI Leadership» como nombre propio, porque es el nombre de un curso de OpenAI Academy. |
| D-03 | Cada documento y plantilla se publica en PDF, con el diseño de las guías, y en DOCX editable. Cada registro se publica en XLSX con una hoja de instrucciones. Todos se generan en desarrollo y se versionan. Producción no genera nada. |
| D-04 | Licencia CC BY 4.0, citada en la portada, en el pie de cada archivo y en las páginas. Sin una licencia confirmada no usamos la expresión «open source». |
| D-05 | Las afirmaciones sobre terceros se verifican en fuentes oficiales. Si una afirmación no se confirma, se elimina. Las tres afirmaciones eliminadas o acotadas están en la tabla siguiente. |
| D-06 | Opción (b): las páginas y la guía 00 están en inglés. Los documentos, las plantillas y los registros se descargan en español. |

Fuentes consultadas para D-05:

| Afirmación | Resultado |
| --- | --- |
| Entregable «AI Strategy Brief Pack» | No se confirmó y se eliminó. TPL-003 se llama «Resumen ejecutivo de estrategia de IA». Lo verifica `test_rutas_publicas`. |
| Cinco principios de OpenAI | Align, Activate, Amplify, Accelerate y Govern son nombres de la guía «Staying ahead in the age of AI». Las descripciones son nuestras. |
| Ley 21.719 | La ley existe, pero las fuentes dan fechas contradictorias de entrada en vigencia. Por eso no publicamos ninguna fecha. |

Las demás referencias (ISO/IEC, NIST, OWASP, EUR-Lex y BCN) tienen su URL oficial en `REFERENCIAS` de `apps/beaif/content.py`.

En todas las páginas y en todos los archivos va siempre el aviso de independencia: BEAIF no está afiliado a OpenAI, ISO, NIST ni a ninguna otra organización citada, y no otorga certificaciones.

## Dónde está cada cosa

| Pieza | Ubicación |
| --- | --- |
| Catálogo en español: pilares, documentos, plantillas, registros, referencias y textos de interfaz | `apps/beaif/content.py` |
| Catálogo en inglés, con los mismos nombres de constantes | `apps/beaif/content_en.py` |
| Vistas para ambos idiomas | `apps/beaif/views.py` |
| Rutas en español | `apps/beaif/urls.py` |
| Rutas en inglés | `apps/beaif/urls_en.py` |
| Páginas, compartidas por ambos idiomas con los textos en `t` | `templates/beaif/` |
| Fuentes de los documentos y las plantillas | `guias/beaif/*.html` |
| Guía 00 en inglés | `guias/beaif/beaif-000-framework-guide.html` |
| Hojas compartidas | `guias/beaif/_adaptar.html`, `_cierre.html`, `_ficha.html`, `_firmas.html` |
| Columnas de los registros | `guias/registros_beaif.py` |
| Generador | `guias/generar.py` (textos de portada y banda en `UI_BEAIF`), `exportar_docx.py`, `exportar_xlsx.py` |
| Archivos publicados, versionados en git | `static/beaif/` |
| Pruebas | `apps/beaif/tests/test_beaif.py`, `tests/e2e/test_beaif.py` |

`rutas()` devuelve las rutas de los dos idiomas. Con ellas se alimentan el sitemap, la prueba de QA de rutas públicas y la prueba e2e de 5 anchos × 2 temas. Una descarga aparece en el sitio solo si su archivo existe en `static/beaif/`.

## Versión en inglés

- Cada elemento en inglés guarda en `original` el título en español. Así `archivo_base` apunta al mismo archivo en español.
- Las páginas en inglés avisan que las descargas están en español.
- La guía 00 en inglés tiene archivos propios (`beaif-000-framework-guide.pdf` y `.docx`), que se generan junto con la guía en español.
- Si cambias un texto de interfaz, cambia la misma clave de `TEXTOS` en los dos catálogos. `test_traducciones_completas` exige las mismas claves y los mismos códigos en ambos idiomas.
- Cada página publica `hreflang` hacia su par en el otro idioma y lleva un selector de idioma en el header.

## Editar un documento o una plantilla

1. Edita la fuente en `guias/beaif/`. El nombre del archivo es el código y el título en minúsculas y sin tildes, por ejemplo `ai-020-estandar-de-operacion-y-monitoreo-de-ia.html`.
2. Cada hoja empieza con `<!-- hoja -->`. Usa solo estas clases de `guias/guia.css`: `entrada`, `tarjetas`, `tarjeta`, `subtitulo`, `lista`, `lista revisar`, `pasos`, `nota`, `table`, `table.control`, `campos` y `campo`.
3. Los documentos AI siguen la estructura de 20 secciones de `ESTRUCTURA`. Cubren todos los temas del catálogo y son agnósticos: un proveedor solo aparece marcado como «Ejemplo».
4. Los indicadores se escriben como fórmula y línea base a medir. Nunca como cifras.
5. Los documentos AI terminan con `{% include "beaif/_cierre.html" with aprueba="..." rel="..." refs="..." revision="..." %}`. En `refs` van los nombres exactos de `REFERENCIAS`, separados por `|`.
6. Las plantillas TPL empiezan con `{% include "beaif/_ficha.html" with origen="..." %}` y terminan con `{% include "beaif/_firmas.html" %}`.
7. Cita solo códigos que existan en el catálogo. Lo verifica `test_codigos_citados_existen`.
8. Nunca publiques marcadores `[...]` o `PENDIENTE`. Los espacios para completar usan la clase `campo`.

## Editar un registro

Cada registro se define en `guias/registros_beaif.py` con `proposito`, `responsable`, `actualizacion`, `uso` y `columnas`. Cada columna es `(nombre, descripción, opciones)`.

Las opciones de lista no llevan comas y, juntas, no superan los límites de Excel. Lo verifica `test_listas_de_registros_validas_para_excel`.

## Agregar un documento nuevo

1. Agrega el elemento en `apps/beaif/content.py` (`_doc`, `Plantilla` o `Registro`) con el siguiente código libre.
2. Agrega su traducción en `apps/beaif/content_en.py`.
3. Crea su fuente en `guias/beaif/` o su definición en `guias/registros_beaif.py`.
4. Genera los archivos.
5. Actualiza las pruebas de conteo, como `test_framework_completo_publicado`, y la tarjeta BEAIF de `templates/core/secciones/_insights.html`.

## Generar y revisar

Desde `web/`:

```powershell
$py = ".\.venv\Scripts\python.exe"
& $py guias/generar.py beaif AI-020 TPL-013 REG-014
& $py guias/generar.py beaif BEAIF-000
& $py guias/generar.py beaif
```

- Con el código `BEAIF-000` se regeneran las dos guías, en español y en inglés. Sin códigos se regenera todo BEAIF.
- Si el contenido de una hoja desborda la página, el generador termina con error. Para corregirlo, divide la hoja con otro `<!-- hoja -->` o acorta el contenido. La última hoja lleva la banda de contacto, que ocupa espacio adicional.
- Revisa al menos un PDF a ojo y comprueba que el DOCX abre en Word.
- Versiona la fuente y los archivos generados en el mismo commit.

## Publicar

Sigue el flujo `rama → develop → main` y la definición de hecho de AGENTS.md. Si la página cambia, agrega una tarea de verificación visual: revisa las rutas afectadas con `?tema=light` y `?tema=dark` a 320, 768 y 1440 px. Llevar los cambios a producción requiere una solicitud explícita.
