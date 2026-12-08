# 07 · Decisiones del dueño

Cada decisión tiene un **valor por defecto** para que ningún agente quede bloqueado. Cuando Bastián responda, se anota la respuesta y la fecha, y se crea o actualiza la tarjeta afectada.

| ID | Pregunta | Valor por defecto (se usa mientras no haya respuesta) | Afecta | Respuesta |
| --- | --- | --- | --- | --- |
| D-01 | ¿El «Diagnóstico» es la oferta de entrada? ¿Tiene precio publicado o un rango? | Sí, el diagnóstico es el CTA principal. **Sin precio publicado.** | Hero, FAQ 1, servicios | |
| D-02 | ¿Se aprueba el tagline «Software a medida, medido antes de construirlo»? | Sí, provisionalmente. | Hero, OG, títulos | |
| D-03 | ¿Hay casos de clientes publicables, con autorización? ¿Cuáles? | No hay. La sección Casos queda oculta (código listo, sin contenido) y la prueba técnica es la tecnología propia. | BSK-048, portada | |
| D-04 | Datos de la empresa: RUT, año de inicio de actividades, ¿atiende presencial en la RM?, plazo de primera respuesta, ¿emite factura electrónica?, ¿modelo de equipo (solo fundador o una red de especialistas)? | Se muestran solo la razón social y la sede. **Se ocultan** los campos sin dato. | Cajetín, empresa, FAQ, contacto | |
| D-05 | ¿El código y la documentación quedan siempre a nombre del cliente? | Se omite la afirmación hasta que se confirme. | Método, FAQ 3, servicio 01 | |
| D-06 | ¿Correo comercial en el .cl (por ejemplo, contacto@blandskron.cl)? | Se sigue usando contacto@blandskron.com, configurable con `CONTACT_EMAIL_PUBLIC`. | Contacto, pie, JSON-LD | |
| D-07 | Hosting: ¿cPanel con Python App (como el .com) o Docker en un VPS? | cPanel Python App con `passenger_wsgi.py`. | BSK-023, BSK-080/081 | |
| D-08 | ¿Habrá fotografías reales (del fundador o del equipo trabajando)? | No. Se lanza solo con diagramas y capturas de productos propios. | Hero, empresa | |
| D-09 | ¿Cuánto tiempo se conservan los datos de contacto? | 24 meses desde el último contacto. Después se anonimizan los leads descartados. | Privacidad, comando `purgar_leads` | |
| D-10 | ¿Se menciona la Ley 21.719 (protección de datos) y la Ley 21.663 (ciberseguridad) en el servicio de ciberseguridad y en la política de privacidad? | Se menciona de forma genérica: «nuevas obligaciones de protección de datos personales», sin número de ley, hasta que lo valide una asesoría legal. | Servicio 04, privacidad | |
| D-11 | ¿Analítica web? | Ninguna. Sin cookies, sin banner y con la CSP cerrada. Si más adelante se quiere, se evaluará una alternativa sin cookies y autohospedada en otra tarjeta. | CSP, privacidad | |
| D-12 | ¿Dónde vive el código del .com después de la limpieza? | En un repositorio privado nuevo, `github.com/Blandskron/blandskron-web-2026`, creado por el dueño (BSK-001). | BSK-001, BSK-091 | |
| D-13 | ¿El .com debe enlazar al .cl en su pie («Empresa: BLANDSKRON SpA»)? | Sí. Se hace en el repositorio del .com, fuera de este roadmap. | Patrón compartido 6 | |
| D-14 | Tema por defecto si el sistema no expresa preferencia. | Claro (papel). | `theme.js` | |
