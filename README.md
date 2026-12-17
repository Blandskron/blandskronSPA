# BLANDSKRON.cl

Sitio comercial corporativo de **BLANDSKRON SpA** (`https://blandskron.cl`), empresa chilena de ingeniería de software, inteligencia artificial aplicada, automatización y servicios TI.

Construido con **Django 6.0** y **Python 3.13**, diseñado bajo una arquitectura **Agent-First & Human-Friendly**: documentación clara y autocontenida, contratos explícitos de diseño y seguridad, pruebas unitarias y E2E con accesibilidad automatizada, y despliegue listo para **cPanel (Phusion Passenger)** y **Docker**.

---

## Recorrido visual

![Portada de BLANDSKRON con el diagrama de un agente conectado a conocimiento corporativo y el separador de marca](docs/capturas/inicio.png)

Capturas del sitio en Docker a 1440 px, en los temas claro y oscuro. Abre cada imagen para verla a tamaño completo.

| Soluciones | IA agéntica |
| --- | --- |
| ![Catálogo de las ocho soluciones de ingeniería e IA](docs/capturas/soluciones.png) | ![Pilares y etapas de implementación de agentes de IA](docs/capturas/ia-agentica.png) |
| **Industrias** | **Modelos de servicio** |
| ![Pestañas por industria con ejemplos para retail y consumo](docs/capturas/industrias.png) | ![Cuatro modalidades de trabajo con el equipo de ingeniería](docs/capturas/modelos.png) |
| **Tecnología propia** | **Contacto** |
| ![Plataformas de Blandskron Lab en modo oscuro](docs/capturas/plataformas.png) | ![Formulario para solicitar una reunión y seleccionar necesidades](docs/capturas/contacto.png) |

## Qué incluye el sitio

- **Portada corporativa (`/`):** hero con diagrama de arquitectura *Agente + RAG*, 8 líneas de solución, pilares y ciclo de vida de IA agéntica, 6 industrias con pestañas accesibles WAI-ARIA, 4 modelos de prestación TI, plataformas de Blandskron Lab, certificaciones verificables, tres guías gratuitas en PDF, talento y formulario de contacto real.
- **Catálogo de soluciones (`/servicios/` y `/servicios/<slug>/`):** 8 páginas dedicadas con alcance técnico, entregables, etapas de ejecución, preguntas frecuentes y llamado a la acción con preselección en `/contacto/?necesidad=<clave>`.
- **Blandskron Lab (`/tecnologia-propia/`):** catálogo de los 7 proyectos propios y abiertos (**Agnara**, **KronDocs**, **KronFlow**, **KronShield**, **KronForge**, **KronLearn** y **KronPlan**).
- **KronCode (`/kroncode` y `/en/kroncode`):** sección de producto bilingüe con descargas sincronizadas desde GitHub Releases, documentación, soporte, seguridad y textos legales. Mantenimiento en [`web/docs/kroncode/README.md`](web/docs/kroncode/README.md).
- **KronFlow (`/kronflow` y `/en/kronflow`):** CRM open source para WhatsApp (Apache-2.0) con la misma estructura de producto: instalación, documentación, historial de versiones, soporte, seguridad, términos y privacidad.
- **KronPlan (`/kronplan` y `/en/kronplan`):** planning poker open source en tiempo real (MIT) con la misma estructura de producto. El pie del sitio agrupa KronCode, KronFlow y KronPlan en la columna «Aplicaciones».
- **BEAIF (`/beaif/` y `/en/beaif/`):** BLANDSKRON Enterprise AI Framework, con 8 pilares, 32 documentos base, 20 plantillas y 15 registros descargables en PDF, Word y Excel, bajo licencia CC BY 4.0. Las páginas y la guía 00 también están en inglés. Mantenimiento en [`web/docs/beaif/README.md`](web/docs/beaif/README.md).
- **Casos de clientes (`/casos/`):** gestionados en el admin de Django con restricción de integridad (`publicado ⇒ autorizado_por_cliente`); la sección y sus rutas permanecen ocultas mientras haya menos de 2 casos publicados y autorizados.
- **Empresa y páginas legales:** `/empresa/`, `/cultura/`, `/privacidad/`, `/terminos/`, `/accesibilidad/` y páginas de error `403`, `404`, `500` (autónoma sin BD) y `503`.
- **Captación comercial (`/contacto/`):** modelo `Lead` con exportación CSV segura en admin, flujo PRG (`/contacto/gracias/`), protecciones anti-spam (CSRF, honeypot, marca temporal firmada ≥ 3 s, límite 5/hora por hash HMAC de IP), correos SMTP tolerantes a fallos (acuse con identidad de marca y notificación interna), botón de WhatsApp configurable por entorno y comando de retención `purgar_leads` (24 meses).
- **Calidad pública y SEO:** datos estructurados JSON-LD (`Organization`, `WebSite`, `Service`, `FAQPage`, `BreadcrumbList`), `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/humans.txt`, `/.well-known/security.txt`, imagen OG `1200×630` y redirecciones `301` (`www` → canónico y rutas `.html` legadas).
- **Sistema visual y accesibilidad.** El [adaptador de KronDesignSystem](web/docs/kron.md) conecta 12 tokens con la identidad corporativa en claro y oscuro. Las fuentes Manrope, Inter e IBM Plex Mono se sirven localmente. Playwright y axe-core verifican la portada en cinco anchos y dos temas como parte de la evaluación WCAG 2.2 AA.

## Ramas y entregas

Usa `develop` como base para el trabajo diario. Integra los cambios en `main` mediante pull request con las pruebas de Django y de navegador aprobadas. Las [entregas de GitHub](https://github.com/Blandskron/blandskronSPA/releases) identifican una revisión concreta mediante una etiqueta de versión. El despliegue a producción requiere solicitud y confirmación explícitas por separado.

---

## Estructura del repositorio

| Ruta | Contenido |
| --- | --- |
| [`web/`](web/README.md) | Aplicación Django: `config/`, `apps/` (`core`, `servicios`, `products`, `beaif`, `casos`, `contacto`), `guias/`, `templates/`, `static/`, `tests/e2e/` y `docs/`. |
| [`AGENTS.md`](AGENTS.md) | Guía principal para agentes de código: arquitectura, reglas firmes, comandos y definición de hecho. |
| [`.agents/skills/blandskron-cl-v2/SKILL.md`](.agents/skills/blandskron-cl-v2/SKILL.md) | Skill compacto del sistema de diseño, tokens CSS, componentes y reglas CSP. |
| [`web/docs/despliegue.md`](web/docs/despliegue.md) | Checklist paso a paso para Docker, cPanel / Phusion Passenger y verificación postlanzamiento. |
| [`web/docs/accesibilidad.md`](web/docs/accesibilidad.md) | Matriz de verificación WCAG 2.2 nivel AA. |
| [`web/docs/kron.md`](web/docs/kron.md) | Integración de KronDesignSystem: decisiones, evidencia, límites y reversión. |
| [`scripts/`](scripts/kron.mjs) · [`package.json`](package.json) | Adaptador de tokens KronDesignSystem y comparador de capturas. Node solo se usa en desarrollo y CI. |
| [`docs/capturas/`](docs/capturas/inicio.png) | Imágenes del recorrido visual de este README. |
| [`Dockerfile`](Dockerfile) · [`docker-compose.yml`](docker-compose.yml) | Empaquetado y ejecución local/servidor con Gunicorn y WhiteNoise. |
| [`.github/workflows/django.yml`](.github/workflows/django.yml) | CI en GitHub Actions: tokens de KronDesignSystem, Ruff, `check --deploy`, migraciones, `collectstatic`, `pytest` y E2E Playwright. |

---

## Inicio rápido

### Con Docker (desde la raíz)

1. Copia [`web/example.local.env`](web/example.local.env) a `web/.env` (ignorado por git). Ya trae los valores para HTTP local y muestra los correos en la consola.
2. Levanta el servicio y abre `http://127.0.0.1:8000`:

```sh
docker compose up -d --build
```

### En local con Python 3.13 (desde `web/`)

Consulta la guía completa de entorno virtual, variables de entorno, pruebas y comandos en [`web/README.md`](web/README.md).

---

## Calidad y pruebas

Desde la raíz, verifica los tokens de KronDesignSystem:

```sh
npm ci --ignore-scripts
npm test
```

Los controles de Django (Ruff, `check --deploy`, migraciones, `collectstatic`, `pytest apps` y `pytest tests/e2e`) se ejecutan desde `web/`, como indica [`web/README.md`](web/README.md#calidad-y-pruebas).

---

## Despliegue

El proyecto está listo para publicación en **cPanel / Phusion Passenger** ([`web/passenger_wsgi.py`](web/passenger_wsgi.py)) o **Docker**. Sigue la lista de verificación en [`web/docs/despliegue.md`](web/docs/despliegue.md).

> El sitio estático anterior (Vite) se conserva únicamente como respaldo histórico en el tag git `vanilla-final`. No confundir este repositorio comercial (`blandskron.cl`, primera persona plural) con el sitio personal del fundador (`blandskron.com`).
