# Etapa 1 · Línea base técnica (SEO-E1-002)

Punto de partida medido en producción (`https://blandskron.cl`) antes de los cambios SEO de la etapa. La ficha está en [tareas.md](tareas.md) y el plan en [README.md](README.md).

| Dato | Valor |
| --- | --- |
| Fecha | 15 de diciembre de 2026, entre las 10:41 y las 11:09 (hora de Chile, UTC−3) |
| Código en producción | Incluye BEAIF, `/cultura/` y KronFlow. No incluye SEO-E1-006, que solo agrega pruebas. |
| Herramientas | Lighthouse 13.8.0 con Chrome sin interfaz (`--headless=new`), perfiles móvil (predeterminado) y escritorio (`--preset=desktop`). Rastreo y TTFB con [scripts/linea_base.py](../../scripts/linea_base.py), solo con la biblioteca estándar de Python. |
| Equipo | Notebook con Windows 11 y conexión doméstica en Santiago. Lighthouse avisó en algunas ejecuciones que la CPU es más lenta de lo que espera. |
| Evidencias | [inventario.json](linea-base/inventario.json), [ttfb.json](linea-base/ttfb.json) y [resumen.json](linea-base/resumen.json), con la hora de cada ejecución. Los 78 informes completos de Lighthouse no se versionan por tamaño; se regeneran con los comandos de la sección 7. |

## 1. Resumen

- **Las 13 plantillas cumplen hoy la meta de O2** (rendimiento ≥ 95, accesibilidad 100, buenas prácticas 100 y SEO 100) en móvil y escritorio, salvo la **accesibilidad del detalle de servicio: 98**, por un salto en el orden de encabezados (`heading-order`, un `<h4>` sin `<h3>` previo).
- **LCP en móvil** entre 0,92 y 1,22 s en las páginas generales. KronFlow (2,06 s) y KronCode (1,61 s) son las más lentas, porque su imagen principal es un PNG (`bandeja.png` pesa 171 KB en KronFlow).
- **CLS** prácticamente 0 y **TBT** de 0 ms en mediana en casi todas las plantillas.
- **Peso total** de 109 a 118 KB por página general y de 249 a 281 KB en KronCode y KronFlow.
- **TTFB del servidor** entre 38 y 73 ms de mediana en caliente desde Santiago. No observamos el arranque en frío de 1,55 s que registró la auditoría.
- **Rastreo:** 77 URL, todas 200, con canonical a sí mismas, un H1 y presencia en el sitemap. Ninguna está a más de 3 clics de la portada.
- **Brechas que confirma la medición:** HTTP sin redirección ni HSTS (SEO-E1-004), títulos y H1 repetidos entre idiomas y entre páginas legales (SEO-E1-009 y 014) y `/servicios/` a 2 clics con 9 enlaces entrantes (SEO-E1-015).

## 2. Lighthouse por plantilla

Mediana de 3 ejecuciones válidas y, entre paréntesis, el rango cuando varía. LCP en segundos; TBT y TTFB (`server-response-time`) en milisegundos; peso total transferido en KB. INP no existe en laboratorio: se informa TBT. «Err.» cuenta las ejecuciones en que Lighthouse falló con `NO_NAVSTART` (no pudo grabar la traza de carga); esas no son mediciones, se archivaron y se repitieron hasta tener 3 válidas. No se descartó ninguna ejecución válida.

| Plantilla | Ruta |
| --- | --- |
| Portada | `/` |
| Servicios | `/servicios/` |
| Detalle de servicio | `/servicios/ingenieria-de-software/` |
| Tecnología propia | `/tecnologia-propia/` |
| Empresa | `/empresa/` |
| Cultura | `/cultura/` (no estaba en la ficha; se publicó después del plan) |
| Contacto | `/contacto/` |
| Legal | `/privacidad/` |
| KronCode | `/kroncode` |
| KronFlow | `/kronflow` (no estaba en la ficha; se publicó después del plan) |
| BEAIF portada | `/beaif/` |
| BEAIF pilar | `/beaif/pilares/estrategia-y-liderazgo/` |
| BEAIF catálogo | `/beaif/plantillas/` |

### 2.1 Móvil

| Plantilla | Rend. | Acc. | BP | SEO | LCP (s) | CLS | TBT (ms) | TTFB (ms) | KB | Err. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Portada | 100 | 100 | 100 | 100 | 1,22 (1,01–1,24) | 0,000 | 0 (0–2) | 170 (133–172) | 118 | 5 |
| Servicios | 100 (99–100) | 100 | 100 | 100 | 0,92 (0,92–1,10) | 0,000 | 56 (0–132) | 71 (65–88) | 111 | 0 |
| Detalle de servicio | 100 | 98 | 100 | 100 | 1,04 (0,93–1,08) | 0,000 | 0 (0–38) | 150 (138–167) | 111 | 2 |
| Tecnología propia | 100 | 100 | 100 | 100 | 0,93 (0,93–1,04) | 0,000 | 0 | 145 (93–246) | 109 | 2 |
| Empresa | 100 (98–100) | 100 | 100 | 100 | 1,04 (0,93–1,06) | 0,000 | 0 (0–161) | 92 (90–126) | 110 | 0 |
| Cultura | 100 | 100 | 100 | 100 | 0,93 (0,92–1,04) | 0,000 | 0 (0–61) | 111 (98–115) | 115 | 2 |
| Contacto | 100 | 100 | 100 | 100 | 0,93 (0,93–1,14) | 0,000 | 0 (0–23) | 93 (85–143) | 110 | 1 |
| Legal | 100 | 100 | 100 | 100 | 0,92 (0,92–0,97) | 0,002 | 52 (0–53) | 52 (51–97) | 110 | 0 |
| KronCode | 100 | 100 | 100 | 100 | 1,61 (1,53–1,62) | 0,000 | 0 | 99 (50–157) | 249 | 0 |
| KronFlow | 99 | 100 | 100 | 100 | 2,06 (2,05–2,11) | 0,000 | 0 | 86 (54–88) | 281 | 1 |
| BEAIF portada | 100 | 100 | 100 | 100 | 1,09 (1,00–1,10) | 0,000 | 0 (0–46) | 153 (91–501) | 114 | 2 |
| BEAIF pilar | 100 (99–100) | 100 | 100 | 100 | 1,03 (1,01–1,04) | 0,000 | 2 (0–38) | 124 (55–379) | 113 | 0 |
| BEAIF catálogo | 100 | 100 | 100 | 100 | 0,99 (0,93–1,07) | 0,000 | 0 | 122 (117–489) | 113 | 0 |

### 2.2 Escritorio

| Plantilla | Rend. | Acc. | BP | SEO | LCP (s) | CLS | TBT (ms) | TTFB (ms) | KB | Err. |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Portada | 100 (98–100) | 100 | 100 | 100 | 0,31 (0,26–0,33) | 0,000 (0,000–0,003) | 0 (0–120) | 151 (129–184) | 118 | 1 |
| Servicios | 100 | 100 | 100 | 100 | 0,36 (0,35–0,37) | 0,000 | 0 (0–11) | 64 (62–149) | 111 | 0 |
| Detalle de servicio | 100 | 98 | 100 | 100 | 0,29 (0,26–0,30) | 0,000 | 0 (0–6) | 106 (103–186) | 111 | 1 |
| Tecnología propia | 100 | 100 | 100 | 100 | 0,30 (0,27–0,32) | 0,000 | 0 | 101 (100–114) | 109 | 2 |
| Empresa | 100 | 100 | 100 | 100 | 0,28 (0,26–0,34) | 0,000 | 0 | 66 (55–105) | 110 | 2 |
| Cultura | 100 | 100 | 100 | 100 | 0,33 (0,30–0,33) | 0,006 | 16 (0–16) | 81 (81–123) | 115 | 0 |
| Contacto | 100 (99–100) | 100 | 100 | 100 | 0,28 (0,27–0,39) | 0,000 | 0 | 109 (71–128) | 110 | 0 |
| Legal | 100 | 100 | 100 | 100 | 0,29 (0,28–0,33) | 0,000 (0,000–0,003) | 0 (0–3) | 97 (87–195) | 110 | 0 |
| KronCode | 100 | 100 | 100 | 100 | 0,39 (0,38–0,41) | 0,000 | 0 | 81 (66–82) | 249 | 0 |
| KronFlow | 100 | 100 | 100 | 100 | 0,47 (0,46–0,49) | 0,000 | 0 | 93 (91–117) | 281 | 4 |
| BEAIF portada | 100 | 100 | 100 | 100 | 0,29 (0,29–0,35) | 0,000 | 0 | 127 (74–143) | 114 | 0 |
| BEAIF pilar | 100 | 100 | 100 | 100 | 0,33 (0,32–0,43) | 0,000 | 0 | 157 (133–182) | 113 | 0 |
| BEAIF catálogo | 100 | 100 | 100 | 100 | 0,28 (0,28–0,29) | 0,000 | 0 | 112 (106–198) | 113 | 0 |

### 2.3 Hallazgos para otras tareas

| Hallazgo | Tarea |
| --- | --- |
| `heading-order` en el detalle de servicio: un `<h4>` sigue a un `<h2>` sin `<h3>` intermedio. Afecta a las 8 páginas de servicio, que comparten plantilla. | SEO-E1-018 o 020 |
| Imagen principal de KronFlow en PNG de 171 KB, que explica su LCP móvil de 2,06 s. KronCode muestra el mismo patrón. | SEO-E1-012 |
| La portada en móvil fue la plantilla con más errores `NO_NAVSTART` (5). Es inestabilidad de la herramienta, pero conviene repetir su medición en 012 y 038. | SEO-E1-012 y 038 |

## 3. TTFB y peso del HTML

TTFB medido con `http.client` desde el inicio de la solicitud hasta la primera respuesta, incluida la conexión TCP y TLS. «Primera» es la primera solicitud de la sesión; «caliente», la mediana de las 5 siguientes. Las cifras de Lighthouse de la sección 2 son más altas porque se miden dentro de Chrome con el perfil de red de cada dispositivo.

| Plantilla | Primera (ms) | Caliente, mediana (rango) en ms | HTML (KB) |
| --- | --- | --- | --- |
| Portada | 106 | 73 (58–117) | 59,0 |
| Servicios | 56 | 51 (44–68) | 18,4 |
| Detalle de servicio | 44 | 56 (41–72) | 22,4 |
| Tecnología propia | 66 | 47 (42–56) | 14,7 |
| Empresa | 69 | 53 (43–89) | 18,2 |
| Cultura | 78 | 54 (48–68) | 40,7 |
| Contacto | 51 | 49 (43–66) | 14,5 |
| Legal | 35 | 38 (33–77) | 14,7 |
| KronCode | 48 | 41 (37–78) | 14,2 |
| KronFlow | 58 | 59 (42–65) | 15,3 |
| BEAIF portada | 60 | 51 (42–272) | 25,7 |
| BEAIF pilar | 58 | 51 (46–64) | 22,8 |
| BEAIF catálogo | 74 | 57 (45–76) | 28,6 |

`http://blandskron.cl/` respondió 200, sin `Location`, y la respuesta HTTPS no trae `Strict-Transport-Security`. Lo resuelve SEO-E1-004.

## 4. Inventario de URL rastreables

Rastreo en anchura desde la portada, siguiendo solo enlaces `<a href>` internos y sin seguir archivos estáticos. «Prof.» son los clics desde la portada; «Entrantes», las páginas distintas que enlazan a la URL. El rastreo encontró las 77 URL del sitemap y ninguna fuera de él.

Todas respondieron 200, tienen un canonical igual a su propia URL, exactamente un H1 y `robots` `index, follow`. Los títulos y los H1 de cada URL están en [inventario.json](linea-base/inventario.json).

Repeticiones detectadas, para SEO-E1-009 y 014:

- **Títulos iguales en español e inglés:** las portadas de KronCode, KronFlow y BEAIF.
- **H1 repetidos:** «Política de privacidad» (2), «Términos de uso» (3), y en productos «Documentación», «Historial de versiones», «Seguridad» y sus equivalentes en inglés, más los H1 de las portadas de producto en ambos idiomas.

Enlazado interno, para SEO-E1-015 y 022:

- `/servicios/` está a 2 clics y recibe 9 enlaces: el header no lo enlaza.
- `/servicios/datos-y-analitica/` y `/servicios/cloud-y-devops/` reciben 9 enlaces, frente a 16 de los otros servicios.
- Los pilares de BEAIF reciben 4 o 5 enlaces, el mínimo del sitio.
- Las páginas en inglés de KronCode, KronFlow y BEAIF están a 2 o 3 clics.

| URL | Prof. | Entrantes | HTML (KB) | TTFB (ms) |
| --- | --- | --- | --- | --- |
| `/` | 0 | 76 | 59,0 | 115 |
| `/accesibilidad/` | 1 | 16 | 11,9 | 36 |
| `/beaif/` | 1 | 31 | 25,7 | 50 |
| `/contacto/` | 1 | 46 | 14,5 | 44 |
| `/cultura/` | 1 | 16 | 40,7 | 53 |
| `/empresa/` | 1 | 16 | 18,2 | 40 |
| `/kroncode` | 1 | 25 | 14,2 | 50 |
| `/kronflow` | 1 | 25 | 15,3 | 78 |
| `/privacidad/` | 1 | 48 | 14,7 | 48 |
| `/servicios/automatizacion-inteligente/` | 1 | 16 | 22,5 | 43 |
| `/servicios/ciberseguridad-y-gobierno-de-ia/` | 1 | 16 | 22,6 | 66 |
| `/servicios/cloud-y-devops/` | 1 | 9 | 22,4 | 47 |
| `/servicios/consultoria-y-formacion/` | 1 | 16 | 22,4 | 48 |
| `/servicios/datos-y-analitica/` | 1 | 9 | 22,3 | 44 |
| `/servicios/ia-generativa-y-agentes/` | 1 | 16 | 22,5 | 104 |
| `/servicios/ingenieria-de-software/` | 1 | 16 | 22,4 | 48 |
| `/servicios/rag-y-conocimiento-corporativo/` | 1 | 16 | 22,5 | 41 |
| `/tecnologia-propia/` | 1 | 16 | 14,7 | 56 |
| `/terminos/` | 1 | 44 | 12,2 | 71 |
| `/beaif/ciclo/` | 2 | 14 | 14,9 | 46 |
| `/beaif/estructura/` | 2 | 14 | 13,1 | 41 |
| `/beaif/pilares/arquitectura-y-tecnologia/` | 2 | 5 | 23,4 | 52 |
| `/beaif/pilares/auditoria-y-mejora-continua/` | 2 | 4 | 21,7 | 48 |
| `/beaif/pilares/estrategia-y-liderazgo/` | 2 | 4 | 22,8 | 50 |
| `/beaif/pilares/gobernanza-etica-y-cumplimiento/` | 2 | 5 | 23,0 | 52 |
| `/beaif/pilares/implementacion-y-operacion/` | 2 | 5 | 24,0 | 67 |
| `/beaif/pilares/medicion-impacto-y-valor/` | 2 | 5 | 21,9 | 56 |
| `/beaif/pilares/personas-cultura-y-adopcion/` | 2 | 5 | 23,8 | 56 |
| `/beaif/pilares/seguridad-privacidad-y-datos/` | 2 | 5 | 23,3 | 62 |
| `/beaif/plantillas/` | 2 | 14 | 28,6 | 45 |
| `/beaif/referencias/` | 2 | 14 | 17,9 | 265 |
| `/beaif/registros/` | 2 | 14 | 19,9 | 42 |
| `/en/beaif/` | 2 | 14 | 25,3 | 64 |
| `/en/kroncode` | 2 | 8 | 14,1 | 41 |
| `/en/kronflow` | 2 | 8 | 15,1 | 37 |
| `/kroncode/changelog` | 2 | 8 | 11,6 | 39 |
| `/kroncode/docs` | 2 | 8 | 12,6 | 41 |
| `/kroncode/download` | 2 | 8 | 11,9 | 42 |
| `/kroncode/privacy` | 2 | 8 | 15,9 | 40 |
| `/kroncode/security` | 2 | 8 | 11,7 | 59 |
| `/kroncode/support` | 2 | 8 | 12,5 | 38 |
| `/kroncode/terms` | 2 | 8 | 12,3 | 41 |
| `/kronflow/changelog` | 2 | 8 | 12,0 | 40 |
| `/kronflow/docs` | 2 | 8 | 13,4 | 46 |
| `/kronflow/download` | 2 | 8 | 13,5 | 46 |
| `/kronflow/privacy` | 2 | 8 | 13,4 | 50 |
| `/kronflow/security` | 2 | 8 | 12,2 | 50 |
| `/kronflow/support` | 2 | 8 | 12,2 | 48 |
| `/kronflow/terms` | 2 | 8 | 12,7 | 39 |
| `/servicios/` | 2 | 9 | 18,4 | 39 |
| `/en/beaif/cycle/` | 3 | 14 | 14,9 | 46 |
| `/en/beaif/pillars/architecture-and-technology/` | 3 | 5 | 23,2 | 58 |
| `/en/beaif/pillars/audit-and-continuous-improvement/` | 3 | 4 | 21,5 | 60 |
| `/en/beaif/pillars/governance-ethics-and-compliance/` | 3 | 5 | 22,8 | 50 |
| `/en/beaif/pillars/implementation-and-operations/` | 3 | 5 | 23,7 | 51 |
| `/en/beaif/pillars/measurement-impact-and-value/` | 3 | 5 | 21,8 | 62 |
| `/en/beaif/pillars/people-culture-and-adoption/` | 3 | 5 | 23,5 | 113 |
| `/en/beaif/pillars/security-privacy-and-data/` | 3 | 5 | 23,1 | 76 |
| `/en/beaif/pillars/strategy-and-leadership/` | 3 | 4 | 22,6 | 46 |
| `/en/beaif/references/` | 3 | 14 | 17,9 | 48 |
| `/en/beaif/registers/` | 3 | 14 | 19,7 | 50 |
| `/en/beaif/structure/` | 3 | 14 | 13,1 | 122 |
| `/en/beaif/templates/` | 3 | 14 | 28,0 | 48 |
| `/en/kroncode/changelog` | 3 | 8 | 11,4 | 70 |
| `/en/kroncode/docs` | 3 | 8 | 12,4 | 57 |
| `/en/kroncode/download` | 3 | 8 | 11,7 | 61 |
| `/en/kroncode/privacy` | 3 | 8 | 15,2 | 54 |
| `/en/kroncode/security` | 3 | 8 | 11,5 | 43 |
| `/en/kroncode/support` | 3 | 8 | 12,3 | 57 |
| `/en/kroncode/terms` | 3 | 8 | 12,0 | 43 |
| `/en/kronflow/changelog` | 3 | 8 | 11,9 | 38 |
| `/en/kronflow/docs` | 3 | 8 | 13,2 | 46 |
| `/en/kronflow/download` | 3 | 8 | 13,3 | 41 |
| `/en/kronflow/privacy` | 3 | 8 | 13,2 | 54 |
| `/en/kronflow/security` | 3 | 8 | 12,1 | 56 |
| `/en/kronflow/support` | 3 | 8 | 12,0 | 35 |
| `/en/kronflow/terms` | 3 | 8 | 12,5 | 39 |

## 5. Datos de campo (CrUX)

Sin dato. No consultamos la API de PageSpeed Insights ni de CrUX. Un sitio con este tráfico probablemente no alcanza el umbral de CrUX, y la fuente prevista es el informe de Core Web Vitals de Search Console, que se habilita con SEO-E1-003. Cuando exista, se agrega aquí con su fecha.

## 6. Limitaciones

- **Una sola sesión y una sola red.** Las 78 ejecuciones válidas se hicieron en 25 minutos desde un mismo equipo. La red doméstica y la carga del servidor compartido pueden variar a otras horas. Por eso se informa el rango.
- **CPU del equipo.** Lighthouse avisó en algunas ejecuciones móviles que la CPU es más lenta de lo que espera, lo que tiende a bajar el puntaje de rendimiento, no a subirlo.
- **Errores de la herramienta.** Hubo 25 fallos `NO_NAVSTART` entre las 103 ejecuciones lanzadas. Se archivaron y se repitieron. Los resultados válidos no se filtraron.
- **Arranque en frío.** No podemos forzar que Passenger detenga la aplicación. La «primera» solicitud de la sección 3 es solo la primera de la sesión.
- **INP.** Solo existe como dato de campo. En laboratorio se usa TBT.
- **BEAIF** ya está publicado, así que no hace falta repetir su medición después de SEO-E1-004 por ese motivo. Sí hay que repetir todo en SEO-E1-012 y 038 para comparar.

## 7. Cómo repetir la medición

Desde `web/`, con Node y Chrome instalados (Lighthouse se usa con `npx`):

```powershell
$py = ".\.venv\Scripts\python.exe"
$salida = "$env:TEMP\linea-base"
& $py scripts/linea_base.py inventario --salida $salida
& $py scripts/linea_base.py ttfb --salida $salida
& $py scripts/linea_base.py lighthouse --salida $salida --ejecuciones 3
& $py scripts/linea_base.py resumen --salida $salida
```

`lighthouse` retoma donde quedó: conserva las ejecuciones válidas y repite las fallidas hasta 4 veces. `resumen` imprime las tablas de la sección 2 y escribe `resumen.json`.
