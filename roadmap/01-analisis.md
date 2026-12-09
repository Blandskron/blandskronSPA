# 01 · Análisis del estado actual

Revisión del 8 de diciembre de 2026. Sin cambios en código.

> **Documento histórico.** Describe el estado previo a la migración. Desde el 2026-12-09 (BSK-090/091) `main` ya no contiene el sitio vanilla (`src/`, `public/`, `scripts/`, `tests/`, `docs/`, `deploy/`, etc.: se conserva en el tag `vanilla-final`) ni la carpeta local `blandskron-web-2026/` (su código vive en `github.com/Blandskron/blandskron-web-2026`). Los problemas P4, P7 y P8 ya están resueltos.

## 1. Inventario

### 1.1 Sitio comercial actual (blandskron.cl): raíz de este repositorio

| Elemento | Detalle |
| --- | --- |
| Repositorio | `github.com/Blandskron/blandskronSPA`, rama `main`, 4 commits. **Hay cambios sin commitear** (temas, `motion.ts`, `navigation.css`, `themes.css`, `public/theme.js` y otros). |
| Stack | HTML estático, CSS por secciones (`src/styles/*.css`), TypeScript (`src/navigation.ts`, `src/motion.ts`) y Vite 8. Fuentes locales: Inter, Manrope y JetBrains Mono. Sin backend. |
| Páginas | `index.html` (portada), `404.html`, `privacidad/index.html`, `terminos/index.html`. |
| Composición | `scripts/site-layout.mjs` inserta cabecera secundaria, pie, WhatsApp y selector de tema al compilar. Configuración en `config/site.json` (`whatsapp`, `legalApproved`). |
| Calidad | Playwright con axe (`tests/*.spec.mjs`), html-validate, ESLint, Prettier y Lighthouse (`scripts/lighthouse.mjs`). CI en `.github/workflows/quality.yml`. |
| Despliegue | Cloudflare Pages (`public/_headers`, `_redirects`) o cPanel/LiteSpeed (`deploy/litespeed/.htaccess`). Hay ZIP en `release/`. |
| Documentación | `docs/` (accesibilidad, auditorías, cumplimiento, lanzamiento, rendimiento y SEO). Sirve como referencia de requisitos ya resueltos. |

**Estructura de la portada:** hero con órbitas («ENGINEERING CORE») → 01 Qué hacemos (bento de 5 servicios) → 02 Filosofía (diagrama «BL — 001») → 03 Proyectos (Agnara y agente documental) → 04 Cómo trabajamos (4 pasos) → cita «El principio BLANDSKRON» → 05 Contacto (mailto y WhatsApp).

### 1.2 Sitio personal (blandskron.com): `blandskron-web-2026/`

| Elemento | Detalle |
| --- | --- |
| Control de versiones | **No es un repositorio git** y aparece sin seguimiento (`??`) dentro del repo del .cl. Contiene `blandskron/.env` con secretos reales y `db_blandskron.sqlite3`. Riesgo alto de perderlo o de commitear secretos por accidente: lo resuelve **BSK-001**. |
| Stack | Django 6.0.11, Python 3.13, SQLite, WhiteNoise, Gunicorn, Docker Compose y `passenger_wsgi.py` (cPanel). |
| Apps | `landing` (portada, contacto con `ContactMessage`, credenciales, fichas de proyectos y capacidades, páginas legales y errores) y `blog` (editorial completo con API REST, MCP, agentes, programación de publicaciones y medios). |
| Front | `static/css/core.css` (utilidades estilo Tailwind fusionadas, unas 1.600 líneas), `site.css`, `theme.css` e `intro.css`. Poppins desde Google Fonts. Violeta `#8B5CF6` sobre `#0F0F0F`. JS en `static/js/`. |
| Piezas reutilizables para el .cl | `blandskron/security.py` (middleware CSP), `blandskron/seo.py` (`structured_data`), `blandskron/links.py` (enlaces externos), el envío de correos de `landing/views.py` (`_send_contact_emails`), las vistas `robots_txt`, `sitemap_xml`, `security_txt` y `humans_txt`, los manejadores de error, `Dockerfile`, `docker-compose.yml`, `docker-entrypoint.sh`, `passenger_wsgi.py` y los patrones de variables de entorno de `settings.py`. |
| Separador | `templates/landing/partials/_section-separator.html`: línea, símbolo B en SVG de 17×31 y línea. Estilos en `site.css`, clases `.services-sep*`. **Es el elemento que se lleva al .cl** (ver [03-design-system.md §5](03-design-system.md#5-componentes-webtemplatescomponents-y-partials)). |
| Documentación rota | `AGENTS.md` y `README.md` remiten a `docs/agent/*.md` y `docs/ROADMAP.md`, que no existen. No hay que copiar esos enlaces al nuevo proyecto. |

### 1.3 Sitios publicados

| | blandskron.com | blandskron.cl |
| --- | --- | --- |
| Voz | Primera persona singular («Construyo», «Diseño»), tuteo, cercana y reflexiva. | Primera persona plural («Desarrollamos»), tuteo, corporativa, con eslóganes cortos. Mezcla rótulos en inglés. |
| Navegación | Blog, Sobre mí, Servicios, Formación, Contacto. CTA «Solicitar asesoría». | Capacidades, Nuestro enfoque, Proyectos, Cómo trabajamos. CTA «Hablemos de tu proyecto» (mailto). |
| Conversión | Formulario con consentimiento, correo, WhatsApp y LinkedIn. | Solo `mailto` y WhatsApp. **Sin formulario ni registro de contactos.** |
| Correo | contacto@blandskron.com | contacto@blandskron.com (el mismo dominio .com) |

## 2. Diagnóstico

### 2.1 Fortalezas que hay que conservar

1. HTML semántico, enlace para saltar al contenido, foco gestionado, menú móvil nativo con `<details>` y respeto de `prefers-reduced-motion`.
2. CSP estricta, sin rastreadores y con fuentes locales en el .cl.
3. Datos estructurados `Organization`, `WebSite` y `Service` por cada servicio.
4. Páginas legales aprobadas (`legalApproved: true`) y documentadas en `docs/cumplimiento.md`.
5. WhatsApp con mensaje precargado (`wa.me`) y comportamiento responsive cuidado.
6. Una cultura de QA (Playwright, axe, Lighthouse) que el nuevo proyecto debe mantener con herramientas de Python.
7. La frase «La buena tecnología no necesita impresionar. Necesita funcionar.»: es el mejor texto actual del .cl y se conserva.

### 2.2 Problemas

| # | Problema | Consecuencia | Se resuelve en |
| --- | --- | --- | --- |
| P1 | El .cl y el .com usan el mismo violeta, el mismo fondo oscuro y la misma estética. | La empresa parece una extensión del portafolio personal. | 02-marca, 03-design-system |
| P2 | Recursos visuales típicos de IA: brillo violeta, órbitas, *bento*, insignias tipo píldora con punto pulsante, texto con degradado, rótulos mono en inglés («01 / INTELLIGENCE»), terminales falsos de adorno y apariciones al hacer scroll. | Poca credibilidad ante un comprador empresarial. | 03-design-system §9 |
| P3 | El mensaje es genérico («Ingeniería para ideas que avanzan»). No dice a quién atiende, qué problema resuelve ni cuál es el siguiente paso. | Baja conversión. | 05-contenido |
| P4 | No hay oferta de entrada: el único paso es escribir un correo. | Fricción, y los contactos no quedan registrados. | BSK-055..058 |
| P5 | Sin páginas por servicio: los servicios son anclas (`#ia`, `#software`, …). | Poco alcance SEO para «desarrollo de software a medida Chile», «automatización de procesos», etc. | BSK-047 |
| P6 | No hay pruebas sociales verificables (casos o clientes) y los proyectos se presentan como experimentos. | Falta de confianza. | BSK-048, D-03 |
| P7 | Dos stacks distintos (Vite estático y Django) para la misma familia de sitios. | Doble mantenimiento. | Migración a Django |
| P8 | El código del .com no está versionado y convive con secretos dentro del repo del .cl. | Riesgo de pérdida o fuga. | BSK-001 |
| P9 | El correo comercial está en el dominio .com. | Mezcla de identidades. | D-06 |

### 2.3 Oportunidades

- **Ley 21.719 de protección de datos personales**, vigente desde diciembre de 2026, y **Ley Marco de Ciberseguridad 21.663**. Muchas pymes buscan ayuda para ordenar datos y controles, y el servicio de ciberseguridad aplicada puede responder a esa demanda. *Verificar redacción y alcance con asesoría legal antes de publicar (D-10).*
- **IA con documentos internos** sin exponer información: una preocupación concreta de las empresas y un punto fuerte técnico (RAG, MCP, Agnara, KronDocs).
- **Tecnología propia y abierta** (Agnara en PyPI, ecosistema Kron) como prueba técnica verificable, presentada como laboratorio de la empresa.
- **Un diagnóstico como producto de entrada**: baja la barrera de compra y genera contactos calificados (D-01).

## 3. Qué se migra, qué se reescribe y qué se descarta

| Origen | Destino | Acción |
| --- | --- | --- |
| Textos del .cl vanilla | `05-contenido.md` | Se reescriben. Solo se conserva la frase del principio y la descripción de los 5 servicios como base. |
| Páginas legales del .cl (`privacidad/`, `terminos/`) | `templates/legal/` | Se migran y se actualizan: ahora hay formulario, así que cambia la finalidad y la conservación de los datos. |
| JSON-LD del .cl | `core/seo.py` | Se migra y se amplía con `FAQPage` y `BreadcrumbList`. |
| `security.py`, `seo.py`, `links.py` y correos del .com | `config/` y `contacto/` | Se copian y adaptan: dominio .cl, CSP sin Google ni Clarity ni KaTeX. |
| Docker y `passenger_wsgi.py` del .com | Raíz y `web/` | Se copian y adaptan. |
| `portfolio.py` del .com (Agnara y Kron) | `servicios/content.py` (tecnología propia) | Se copian los datos, reescritos en primera persona plural. |
| Separador B del .com | `templates/components/_separador.html` | Mismo SVG, estilo nuevo. |
| Blog, editorial, MCP, credenciales y certificados del .com | — | **No se migran.** Son de la marca personal; el .cl enlaza al blog del .com. |
| Vite, TypeScript, Node, Playwright JS y Lighthouse script | — | Se descartan. QA con pytest-playwright y axe-core desde Python. |
| Estética violeta, Poppins, Inter y Manrope | — | Se descartan en el .cl. |
