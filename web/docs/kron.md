# Integración de KronDesignSystem

Auditoría del 12 de diciembre de 2026 sobre main, referencia eb4c5d8. La portada pública respondió HTTP 200. Las comparaciones utilizan Django local con datos de prueba. El manual se consultó mediante sus reglas en la guía corporativa, los tokens y la guía viva. No se encontró un manual independiente en el árbol versionado.

## Decisiones y excepciones

El registro npm ofreció 0.0.0-stage y 0.1.0-alpha.1 (latest y alpha). La segunda distribución es MIT, sin dependencias transitivas instaladas. Su exportación comodín resuelve tokens.json en dist. El adaptador lee los dos temas resueltos y exige igualdad de tipo y valor con el contrato de la web. Convierte espacios y alturas a rem con base 16 para conservar el zoom tipográfico. Mantiene radios y trazos en px. Los alias del sitio aíslan al resto del CSS de la versión alfa.

El perfil brands/blandskron.css propone #171717 de base. La web requiere #4A148C y #2E0B59, blanco #FFFFFF, negro #090909 y los violetas existentes. Se conservan los roles locales de contraste, foco, degradados y estados. El sistema incluye Inter y JetBrains Mono. El sitio sirve Manrope, Inter e IBM Plex Mono con sus métricas de reserva y WOFF2 actuales. Se conservan las duraciones y reduced motion.

core.css y kron.css incluyen reglas de composición y controles bajo .kron. Activar data-brand o data-density junto a esa raíz introduciría estilos ajenos al contrato. Se mantiene data-theme, la preferencia del sistema y el almacenamiento local. No se distribuyen CSS completos, assets ni interactions.js de la alfa. Ningún token importado referencia archivos. Se conservan las cuatro capas y las rutas relativas de fuentes, iconos y marca.

| Nivel | Contrato y decisión |
| --- | --- |
| Átomos | Botón y enlace conservan etiquetas, variantes, iconos y foco. Radio de botón, tamaño tipográfico y alturas salen de KDS. La variante primaria oficial usa fondo negro o blanco. |
| Moléculas | Campos, chips y tarjetas consumen espacios y trazos comunes. Se conservan asociación de errores, consentimiento, protección antispam y enlaces externos. |
| Organismos | Cabecera, secciones y pie reutilizan los mismos alias. Se corrige el salto de nivel del pie mediante cuatro h2 con la misma regla visual. Se conservan Escape, retorno de foco y navegación de pestañas. |
| Plantillas | base.html, parciales, orden de portada y páginas mantienen contratos Django. No se migró ningún componente completo. |

El separador B sigue siendo decorativo y exclusivo. Una futura extensión opcional del perfil podría ofrecer su SVG, líneas y pruebas de geometría en ambos temas, previa autorización de marca. También convendría publicar un perfil corporativo validado y escalas rem nativas. No se cambió el repositorio externo.

## Roadmap y aceptación

Cada ciclo depende del anterior. Para cerrar un ciclo se exige la evidencia indicada. Los límites de cobertura al final siguen abiertos.

| Ciclo | Tarea y criterio de aceptación | Evidencia |
| --- | --- | --- |
| 0 | Caracterizar rutas y estados antes de editar CSS | 132 pruebas, 21 subpruebas, 120 PNG y registros iniciales |
| 1 | Fijar versión, licencia e integridad | package-lock.json, npm ci y npm audit con cero vulnerabilidades |
| 2 | Extraer solo valores comunes a claro y oscuro | scripts/kron.mjs y npm test verifican 12 equivalencias |
| 3 | Sustituir literales repetidos sin cambiar medidas | Comparación de base, componentes y páginas |
| 4 | Preservar símbolos, temas y fuentes | Sin cambios en assets ni separador, contrato Playwright 17×31 |
| 5 | Documentar excepciones y bloquear divergencias | AGENTS.md y trabajo django-checks en CI |
| 6 | Compilar sin Node en producción | 155 estáticos, WhiteNoise local HTTP 200. Despliegue real sin validar |
| 7 | Verificar accesibilidad, navegación y equivalencia | 133 pruebas, 21 subpruebas y comparación de Chromium. Cobertura parcial de motores |
| 8 | Entregar resultados y reversión | Este informe y artefactos locales en test-results |

Se consultaron las skills KDS de diseño, marca, tokens, composición atómica, integración, interacción, movimiento, responsive, WCAG, calidad visual y gobernanza. La búsqueda navigation de UI/UX Pro Max señaló el riesgo de cabeceras fijas. La base ya usa scroll-margin-top. KronForge aporta safe-refactoring. Su árbol consultado no contiene el mismo catálogo visual. Se respeta main del proyecto y se reserva Conventional Commits en español para cambios que se confirmen.

## Reproducción y reversión

1. Desde la raíz ejecutar `npm ci --ignore-scripts`, `npm run build`, `npm test` y `npm audit`. El build actualiza solo la región marcada en tokens.css. CI verifica el resultado sin regenerarlo.
2. Ejecutar los controles Django de AGENTS.md con entorno aislado. Para comparar usar desde web la misma versión de Chromium y el mismo sistema operativo. Establecer CAPTURAS en antes y ejecutar `python -m pytest tests/e2e/capturas.py` sobre el CSS y las plantillas originales conservando el capturador. Repetir con despues en el candidato. Desde la raíz ejecutar `node scripts/comparar.mjs`.
3. En actualizaciones consultar changelog, licencia y exportaciones. Fijar versión exacta, revisar el contrato y regenerar. Bloquear cambios de medidas, contraste o estados sin revisión. Entregar el CSS versionado antes de collectstatic. Docker y Passenger solo necesitan los archivos de web.
4. Para revertir, recuperar del último cambio aprobado el lock, manifiesto npm, adaptador, workflow, pruebas, CSS y parcial de pie como unidad. Antes de esta adopción corresponde a eb4c5d8 sin los archivos nuevos. Repetir pruebas y collectstatic en un entorno limpio. No hay migraciones ni datos que revertir.

## Resultados y límites

Chromium comparó 20 rutas × 390, 768 y 1440 px × dos temas con movimiento reducido. Las 120 imágenes son idénticas byte a byte. El texto, orden, geometría, fondos, fuentes, bordes y espacios coinciden al admitir exclusivamente el cambio de nivel del pie. Sin desbordamiento. El acceso directo a gracias redirige al formulario. La confirmación real se prueba tras el envío local. Sin casos publicados, casos devuelve 404. La matriz incluye guía de estilo y otra ruta inexistente. No cubre visualmente administración, casos publicados, 403, 500 ni todos los estados transitorios.

La suite añade 320 y 1024 en portada, axe-core sin fallos graves en las vistas probadas, teclado, tema persistente, envío inválido y válido, contraste, CSP y SEO. Ruff y migraciones en verde. check --deploy solo informa security.W021. Se revisó visualmente el formulario móvil oscuro. El correo del pie se divide en dos líneas a 390 px, igual que antes. No se cambió la composición.

Lighthouse 12.8.2 móvil en portada local con WhiteNoise, en orden rendimiento, accesibilidad, buenas prácticas y SEO. Base 97/99/100/100. Con pruebas simultáneas 84/100/100/100. En serie se obtuvieron 97/100/100/100 y 99/100/100/100, LCP cercano a 2,11 s y CLS cero. Una tercera muestra fue incompleta. La versión inicial de Lighthouse falló con NO_NAVSTART. Los cuatro CSS suman 11 604 → 11 861 bytes gzip normalizados a LF, 257 bytes adicionales. Sin solicitudes nuevas ni JS adicional.

No se certifica WCAG completa. Faltan lectores de pantalla, revisión manual exhaustiva, Lighthouse por página indexable y verificación real en cPanel, Passenger, Linux y macOS. Firefox y WebKit no iniciaron por bibliotecas ausentes según Playwright (mozglue.dll, nss3.dll, icuin77.dll, entre otras). No se modificó el sistema para resolverlas.

Validación sintáctica local sin errores de análisis en las 20 rutas con html5lib 1.1 y en las hojas de static/css con tinycss2 1.5.1. Las 112 pruebas Django y 21 subpruebas se repitieron tras incorporar la documentación.

## Comprobación adicional en Docker Desktop

Se construyó el servicio con el Dockerfile del proyecto, Gunicorn y WhiteNoise, sin DEBUG. El proyecto Compose blandskron-kron usa volúmenes independientes, correo en memoria y escucha solo en 127.0.0.1:8000. Se verificaron estado healthy, migraciones, check y coincidencia SHA-256 de las cinco hojas CSS con el árbol de trabajo. Los errores 500 y 503 renderizan la referencia versionada a tokens.css. El login de administración recibe el token de borde.

La revisión final unificó el tamaño del selector de tema, espaciados y borde de administración. Se repitieron 133 pruebas y 21 subpruebas. En el contenedor se compararon las 16 rutas del sitemap y tres rutas adicionales en dos temas y tres anchos. De 114 capturas, 113 coincidieron al primer intento. En la redirección de gracias a contacto en claro a 390 px hubo una diferencia transitoria en la cabecera. Al esperar la estabilización de la red se obtuvieron tres coincidencias exactas consecutivas. Sin errores de JavaScript, recursos estáticos fallidos ni desbordamientos en la matriz. La guía de estilo está reservada a DEBUG y queda fuera de esta matriz Docker.

## Auditoría de cobertura previa a main

El mínimo de la separación lateral fluida de .wrap ahora depende de --e-4. Esto vincula también el contenido de mantenimiento 503 al contrato común, incluso sin cabecera, pie ni botones. A 320 px el valor normal sigue siendo 16 px.

La prueba tests/e2e/test_kron.py renderiza documentos Django sobre datos de prueba. Chromium modifica de forma transitoria un token y verifica tanto el cambio de medida como la restauración del valor original dentro del contenido principal o de la marca administrativa. Cubre 29 vistas en claro y oscuro (58 comprobaciones).

- 16 rutas públicas, listado y detalle de casos autorizados simulados, agradecimiento con sesión y guía de estilo.
- Errores 403, 404, 500 y mantenimiento 503.
- Acceso, inicio de administración, listados de casos y contactos y alta de caso.

La comprobación npm test sigue los alias hasta sus consumidores y falla ante tokens sin uso o una hoja desconectada. Se contaron 169 referencias directas a alias KDS en las hojas consumidoras. Base usa 21, componentes 124, páginas 15 y administración 9. Los 12 tokens tienen uso. Los parciales heredan los fundamentos de su documento. El correo HTML y los endpoints de texto o XML no son interfaces del sitio. Las medidas propias sin equivalencia, los controles internos de Django y los componentes de marca mantienen sus contratos. La prueba acredita integración de fundamentos por vista y no exige que cada propiedad venga de KDS.

Tras conectar el mínimo de .wrap se reconstruyó Docker. En la segunda matriz, 113 de 114 PNG coincidieron byte por byte. La portada clara de 390 px difirió en 56 píxeles de la cabecera, como máximo 1/255 por canal RGB. En tres repeticiones, dos PNG fueron idénticos y uno difirió en cinco píxeles con la misma amplitud. El comparador estricto señaló la diferencia. Su variabilidad y localización son compatibles con redondeo de rasterización. Se conserva la referencia original.
