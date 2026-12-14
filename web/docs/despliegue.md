# Guía y checklist de despliegue (`blandskron.cl`)

Guía operativa para publicar el sitio comercial de **BLANDSKRON SpA** en Docker local, staging y producción (cPanel / Phusion Passenger).

## 1. Preparación de variables (`web/.env`)

Partir desde [`web/example.env`](../example.env) y confirmar:

- `DJANGO_SECRET_KEY`: clave aleatoria exclusiva de `blandskron.cl` (≥ 50 caracteres, sin `$` si se usa Docker Compose).
- `DJANGO_DEBUG=false` y `DJANGO_SECURE_SSL_REDIRECT=true` (en staging/producción con HTTPS).
- `DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost,blandskron.cl,www.blandskron.cl` (en staging incluir el subdominio de staging).
- `DJANGO_CSRF_TRUSTED_ORIGINS=https://blandskron.cl,https://www.blandskron.cl`.
- `SITE_NOINDEX=true` en staging; `SITE_NOINDEX=false` en producción.
- `DJANGO_ADMIN_PATH=panel-bsk` (nunca `admin`).
- `EMAIL_HOST=mail.blandskron.com`, `EMAIL_PORT=465`, `EMAIL_USE_SSL=true`, `EMAIL_USE_TLS=false`, `EMAIL_HOST_USER=noreply@blandskron.com` y `EMAIL_HOST_PASSWORD` real.
- `BLANDSKRON_WHATSAPP`: número en formato E.164 (`+569XXXXXXXX`) o vacío para ocultar WhatsApp.

## 2. Prueba local en Docker (antes de cPanel)

Antes de construir, verifica desde la raíz los [tokens de KronDesignSystem](kron.md) con `npm ci --ignore-scripts` y `npm test`. Si actualizaste el paquete, ejecuta primero `npm run build` tras instalarlo y revisa el cambio en tokens.css. Docker y Passenger usan el CSS generado y versionado. No necesitan Node en ejecución.

Para pruebas locales parte desde [`web/example.local.env`](../example.local.env) (nunca subas ese archivo a cPanel; en producción usa exclusivamente [`web/example.env`](../example.env)), luego ejecuta desde la raíz del repo:

```powershell
docker compose up -d --build
docker compose logs -f
```

Probar en `http://127.0.0.1:8000/`: portada, `/servicios/`, `/tecnologia-propia/`, `/empresa/`, `/contacto/` y `/panel-bsk/`. En producción (cPanel), usa siempre [`web/example.env`](../example.env) con `DJANGO_DEBUG=false`.

## 3. Despliegue en cPanel / Phusion Passenger

1. Configurar la **Python App** con Python 3.13, raíz de aplicación `web/`, archivo de entrada [`passenger_wsgi.py`](../passenger_wsgi.py) y punto de entrada `application`.
2. Instalar dependencias: `pip install -r requirements.txt`.
3. Ejecutar comandos de despliegue dentro del entorno virtual de cPanel:

```bash
python manage.py check --deploy
python manage.py migrate --noinput
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

4. Reiniciar la aplicación desde cPanel (`touch tmp/restart.txt` o botón **Restart**).
5. Programar cron mensual de retención de datos (anonimiza leads descartados con > 24 meses):

```bash
python /ruta/al/repo/web/manage.py purgar_leads
```

## 4. Verificación postlanzamiento

Estado comprobado con peticiones HTTP el 12 de diciembre de 2026. Repite la lista completa en cada despliegue.

- [x] `https://blandskron.cl/` responde `200` con CSP estricta.
- [x] La portada no muestra errores en la consola del navegador.
- [ ] `http://blandskron.cl/` redirige a HTTPS y las respuestas HTTPS incluyen `Strict-Transport-Security`. El 12 de diciembre HTTP respondía `200` y faltaba la cabecera. Revisa `DJANGO_SECURE_SSL_REDIRECT=true` en cPanel. HSTS también abarca los subdominios, así que confirma antes que todos funcionen con HTTPS.
- [x] `https://www.blandskron.cl/` redirige `301` → `https://blandskron.cl/`.
- [x] `/index.html`, `/privacidad/index.html` y `/terminos/index.html` redirigen `301`.
- [x] `/sitemap.xml`, `/robots.txt`, `/llms.txt`, `/humans.txt` y `/.well-known/security.txt` responden `200`.
- [x] `/_cota/` responde `404` con `DJANGO_DEBUG=false`.
- [ ] Envío de prueba en `/contacto/` crea `Lead` en `/panel-bsk/` y entrega acuse + notificación por SMTP. Revisa el acuse en Gmail y Outlook.
- [ ] El cron mensual de `purgar_leads` está programado. La política de privacidad compromete esta anonimización.
- [ ] `/kroncode`, `/en/kroncode`, `/beaif/` y `/en/beaif/` responden `200`, sin sesión, con `canonical` y `hreflang` correctos. KronCode tiene pasos adicionales en [su guía](kroncode/README.md#mantenimiento-y-validación).
- [ ] Las descargas de `/static/beaif/` responden `200`: guía 00 en español y en inglés, un PDF, un DOCX y un XLSX.
- [ ] Enviar `https://blandskron.cl/sitemap.xml` en Google Search Console.
