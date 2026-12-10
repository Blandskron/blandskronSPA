# BLANDSKRON.cl

Sitio comercial corporativo de **BLANDSKRON SpA** (`https://blandskron.cl`), empresa chilena de ingeniería de software, inteligencia artificial aplicada, automatización y servicios TI.

Construido con **Django 6.0** y **Python 3.13**, diseñado bajo una arquitectura **Agent-First & Human-Friendly**: documentación clara y autocontenida, contratos explícitos de diseño y seguridad, pruebas unitarias y E2E con accesibilidad automatizada, y despliegue listo para **cPanel (Phusion Passenger)** y **Docker**.

---

## Qué incluye el sitio

- **Portada corporativa (`/`):** hero con diagrama de arquitectura *Agente + RAG*, 8 líneas de solución, pilares y ciclo de vida de IA agéntica, 6 industrias con pestañas accesibles WAI-ARIA, 4 modelos de prestación TI, plataformas de Blandskron Lab, certificaciones verificables, insights, talento y formulario de contacto real.
- **Catálogo de soluciones (`/servicios/` y `/servicios/<slug>/`):** 8 páginas dedicadas con alcance técnico, entregables, etapas de ejecución, preguntas frecuentes y llamado a la acción con preselección en `/contacto/?necesidad=<clave>`.
- **Blandskron Lab (`/tecnologia-propia/`):** catálogo de los 7 proyectos propios y abiertos (**Agnara**, **KronDocs**, **KronFlow**, **KronShield**, **KronForge**, **KronLearn** y **KronPlan**).
- **Casos de clientes (`/casos/`):** gestionados en el admin de Django con restricción de integridad (`publicado ⇒ autorizado_por_cliente`); la sección y sus rutas permanecen ocultas mientras haya menos de 2 casos publicados y autorizados.
- **Empresa y páginas legales:** `/empresa/`, `/privacidad/`, `/terminos/`, `/accesibilidad/` y páginas de error `403`, `404`, `500` (autónoma sin BD) y `503`.
- **Captación comercial (`/contacto/`):** modelo `Lead` con exportación CSV segura en admin, flujo PRG (`/contacto/gracias/`), protecciones anti-spam (CSRF, honeypot, marca temporal firmada ≥ 3 s, límite 5/hora por hash HMAC de IP), correos SMTP tolerantes a fallos, botón de WhatsApp configurable por entorno y comando de retención `purgar_leads` (24 meses).
- **Calidad pública y SEO:** datos estructurados JSON-LD (`Organization`, `WebSite`, `Service`, `FAQPage`, `BreadcrumbList`), `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/humans.txt`, `/.well-known/security.txt`, imagen OG `1200×630` y redirecciones `301` (`www` → canónico y rutas `.html` legadas).
- **Sistema visual y accesibilidad:** Manual de marca Blandskron v1.0 en modo claro y oscuro, fuentes WOFF2 autohospedadas (`Manrope`, `Inter`, `IBM Plex Mono`), CSP estricta sin `unsafe-inline` ni CDN externos, y conformidad **WCAG 2.2 nivel AA** verificada con Playwright + axe-core en 5 anchos × 2 temas.

---

## Estructura del repositorio

| Ruta | Contenido |
| --- | --- |
| [`web/`](web/README.md) | Aplicación Django: `config/`, `apps/` (`core`, `servicios`, `casos`, `contacto`), `templates/`, `static/`, `tests/e2e/` y `docs/`. |
| [`AGENTS.md`](AGENTS.md) | Guía principal para agentes de código: arquitectura, reglas firmes, comandos y definición de hecho. |
| [`.agents/skills/blandskron-cl-v2/SKILL.md`](.agents/skills/blandskron-cl-v2/SKILL.md) | Skill compacto del sistema de diseño, tokens CSS, componentes y reglas CSP. |
| [`web/docs/despliegue.md`](web/docs/despliegue.md) | Checklist paso a paso para Docker, cPanel / Phusion Passenger y verificación postlanzamiento. |
| [`web/docs/accesibilidad.md`](web/docs/accesibilidad.md) | Matriz de verificación WCAG 2.2 nivel AA. |
| [`Dockerfile`](Dockerfile) · [`docker-compose.yml`](docker-compose.yml) | Empaquetado y ejecución local/servidor con Gunicorn y WhiteNoise. |
| [`.github/workflows/django.yml`](.github/workflows/django.yml) | CI en GitHub Actions: Ruff, `check --deploy`, migraciones, `collectstatic`, `pytest` y E2E Playwright. |

---

## Inicio rápido

### Con Docker (desde la raíz)

1. Copia [`web/example.env`](web/example.env) a `web/.env` (ignorado por git).
2. Para probar en HTTP local (`http://127.0.0.1:8000`), descomenta `DJANGO_DEBUG=true` y `DJANGO_SECURE_SSL_REDIRECT=false` en `web/.env`.
3. Levanta el servicio:

```sh
docker compose up -d --build
```

### En local con Python 3.13 (desde `web/`)

Consulta la guía completa de entorno virtual, variables de entorno, pruebas y comandos en [`web/README.md`](web/README.md).

---

## Calidad y pruebas

Desde `web/` (en Windows 11 invoca siempre a través de `.\.venv\Scripts\python.exe -m <módulo>`):

```sh
python -m ruff check .
python -m ruff format --check .
python manage.py check --deploy
python manage.py makemigrations --check --dry-run
python manage.py collectstatic --noinput
python -m pytest apps
python -m pytest tests/e2e
```

---

## Despliegue

El proyecto está listo para publicación en **cPanel / Phusion Passenger** ([`web/passenger_wsgi.py`](web/passenger_wsgi.py)) o **Docker**. Sigue la lista de verificación en [`web/docs/despliegue.md`](web/docs/despliegue.md).

> El sitio estático anterior (Vite) se conserva únicamente como respaldo histórico en el tag git `vanilla-final`. No confundir este repositorio comercial (`blandskron.cl`, primera persona plural) con el sitio personal del fundador (`blandskron.com`).
