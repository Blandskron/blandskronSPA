# KronCode · publicación y evidencia del 13 de diciembre de 2026

Los ocho destinos en español respondieron 404 en producción durante la verificación HTTPS previa al despliegue. No enviar las URL a revisión hasta comprobar el 200 público sin sesión, incluidos los enlaces en inglés. La publicación requiere autorización independiente.

## Valores de distribución

| Campo | Valor previsto |
| --- | --- |
| Nombre | KronCode |
| Website / homepage | https://blandskron.cl/kroncode |
| Privacy policy | https://blandskron.cl/kroncode/privacy |
| Support contact info | https://blandskron.cl/kroncode/support |
| Correo alternativo | contacto@blandskron.com |
| Términos | https://blandskron.cl/kroncode/terms |
| Descargas | https://blandskron.cl/kroncode/download |
| Documentación / help | https://blandskron.cl/kroncode/docs |
| Seguridad | https://blandskron.cl/kroncode/security |
| Historial | https://blandskron.cl/kroncode/changelog |
| bugtracker | https://github.com/Blandskron/KronCode/issues |

En inglés insertar /en antes de /kroncode. Mantener ambas versiones sin barra final. En [Partner Center](https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msi/support-info) usar Website, Privacy policy y Support contact info según el paquete. Declarar el acceso potencial a información personal y la transmisión opcional a terceros. Validar con el binario la información y el consentimiento antes de compartir, las opciones para desactivar transmisiones y las capacidades declaradas según la [política 10.5](https://learn.microsoft.com/en-us/windows/apps/publish/store-policies). Confirmar identidad del editor registrado, canal de correo, base jurídica, plazos reales del buzón, encargados y transferencias antes del envío. No se verificó el buzón ni un paquete distribuible.

Para [Flathub](https://docs.flathub.org/docs/for-app-authors/metainfo-guidelines) usar homepage, help y bugtracker en MetaInfo. Para [Snap Store](https://forum.snapcraft.io/t/store-listing-and-branding/16397) usar la portada y soporte. Validar licencias y manifiestos por plataforma. El [repositorio](https://github.com/Blandskron/KronCode) es público sin licencia identificada en la raíz ni por la API. Confirmar y publicar una licencia antes de anunciarlo como open source.

## Auditoría del código

Revisión estática de [dc23348](https://github.com/Blandskron/KronCode/tree/dc23348341cf863a721d4c7e42e96428525c9864) y ejecución local con datos de prueba para capturas. No incluyó inspección del tráfico de un instalador ni de proveedores reales.

| Fuentes en KronCode | Tratamiento observado |
| --- | --- |
| config/settings.py, apps/core/paths.py, apps/accounts/models.py, static/js/theme.js | SQLite, directorios por usuario, KRONCODE_DATA_DIR, sesión y preferencias |
| apps/projects/models.py, apps/chat/urls.py, apps/agents/models.py | Rutas locales, restricción local por defecto, historial, acciones y borrado de chats |
| apps/accounts/vault.py, apps/models_registry/models.py | Llavero nativo para claves y referencia con indicio en la base |
| apps/inference/backends, apps/models_registry/hf_client.py, apps/runtime/downloader.py | Inferencia local, peticiones con mensajes y parámetros, credenciales, catálogo y descargas |
| apps/audit/models.py, apps/audit/utils.py, desktop/server.py | Eventos con IP opcional, filtrado de secretos y servicio local |
| apps/projects/forms.py, static/js, desktop | Referencia de interfaz a MCP. Sin cliente MCP operativo ni exportador automático de telemetría identificado en el código revisado |

Revisar la política al modificar integraciones, modelos, registros, soporte o permisos. Referencias legales de revisión [Ley 21.719](https://www.bcn.cl/leychile/Navegar?idNorma=1209272) y [RGPD, en especial artículos 3, 6 y 12 a 22](https://eur-lex.europa.eu/eli/reg/2016/679/oj).

## Mantenimiento y validación

Desde web ejecutar `.\.venv\Scripts\python.exe -m apps.products.releases` antes de cada publicación y revisar el cambio de apps/products/kroncode.json. La sincronización manual pagina GitHub Releases, excluye borradores y versiones preliminares y conserva la última instantánea si falla la consulta. Si el JSON falta o es inválido, se muestra un aviso y el enlace a GitHub. Cero releases al revisar. Verificar archivos, plataforma, firma y disponibilidad antes de publicar. El sitio no hace consultas por visitante.

Registrar enlaces HTTPS confirmados en stores de apps/products/catalog.py para Microsoft Store, WinGet, Flathub, Snap Store u otros canales. Verificar identidad del editor e instalación antes de activar cada ficha. Para otro producto registrar slug, repositorio, contenido bilingüe y tiendas, crear su portada en templates/products y sincronizar. La vista, las rutas, el pie, el sitemap y la plantilla interior son compartidos.

## Productos publicados con sección propia

Cada producto recibe su sección solo cuando su desarrollo se da por cerrado. Al publicarla, la tarjeta de la portada y de /tecnologia-propia/ apunta a la sección interna en lugar de GitHub, y la columna «Aplicaciones» del pie del sitio la enlaza.

| Producto | Ruta | Contenido | Contrastado con |
| --- | --- | --- | --- |
| KronCode | /kroncode | apps/products/kroncode.py | Commit dc23348 |
| KronFlow | /kronflow | apps/products/kronflow.py | v2.0.0 (11-12-2026), licencia Apache-2.0 |
| KronPlan | /kronplan | apps/products/kronplan.py | 1.0.1 declarada en pyproject.toml (17-12-2026), licencia MIT |

KronFlow se distribuye como código fuente, así que sus versiones no tienen archivos adjuntos. Sus términos indican que el conector de WhatsApp usa Baileys, que no es una API oficial, y que el proyecto no tiene afiliación con Meta. Revisa ambos puntos en cada versión mayor. La captura de la portada (static/kronflow/bandeja.png) usa datos sintéticos.

KronPlan también se distribuye como código fuente. Sus releases v1.0.0 y v1.0.1 siguen en borrador en GitHub, por eso apps/products/kronplan.json está vacío y las páginas de instalación e historial remiten al CHANGELOG. Al publicar una release, ejecuta la sincronización. La captura de la portada (static/kronplan/mesa.png) proviene de docs/screenshots/current/votacion-dark-1440.png del repositorio y usa datos de ejemplo.

- 119 pruebas de aplicaciones y 24 subpruebas correctas, incluidas solicitudes Django GET y HEAD con HTTPS simulado, CSP, indexación, sitemap y filtros de artefactos.
- 32 pruebas E2E correctas. Chromium y axe cubren las ocho rutas en español e inglés en 320, 390, 768, 1024 y 1440 px, en claro y oscuro. Se comprobaron 160 combinaciones con acceso directo y recarga. Sin desbordes ni incidencias graves o críticas detectadas. [Escritorio](preview-light-1440.png) y [móvil](preview-dark-390.png).
- Después de desplegar, repetir GET y recarga en navegador privado en cada URL. Revisar TLS, CSP, canonical, hreflang, robots.txt, sitemap.xml y ausencia de noindex. Comprobar los enlaces desde la aplicación y las fichas antes de solicitar certificación.
