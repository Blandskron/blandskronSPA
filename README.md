# BLANDSKRON.cl

Sitio comercial corporativo de **BLANDSKRON SpA** (`blandskron.cl`), construido en Django 6.0 y Python 3.13.

| Carpeta | Contenido |
| --- | --- |
| [`web/`](web/README.md) | Proyecto Django: apps, plantillas, estáticos, pruebas y despliegue (Docker y Passenger/cPanel). |
| [`roadmap/`](roadmap/README.md) | Plan, decisiones (`D-01`..`D-15`) y tablero kanban. |
| [`AGENTS.md`](AGENTS.md) | Reglas y comandos para agentes de código. |

Puesta en marcha local, variables de entorno y comandos de calidad: [`web/README.md`](web/README.md).

Con Docker desde la raíz:

```sh
docker compose up --build
```

El sitio estático anterior (Vite) quedó retirado del árbol en BSK-090 y se conserva en el tag `vanilla-final`.
