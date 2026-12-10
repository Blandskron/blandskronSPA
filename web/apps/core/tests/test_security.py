import os
import subprocess
import sys

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.template import Context, Template
from django.test import RequestFactory, SimpleTestCase, TestCase, override_settings
from django.urls import reverse

from apps.core.links import es_url_externa
from config.security import obtener_ip_cliente

EXPECTED_CSP = (
    "default-src 'self'; "
    "base-uri 'self'; "
    "form-action 'self'; "
    "object-src 'none'; "
    "frame-ancestors 'none'; "
    "img-src 'self' data:; "
    "font-src 'self'; "
    "style-src 'self'; "
    "script-src 'self'; "
    "connect-src 'self'; "
    "upgrade-insecure-requests"
)


class SeguridadYEnlacesTests(SimpleTestCase):
    def test_cabeceras_csp_permissions_y_coop_exactas(self):
        # Incluso en una respuesta 404 con DEBUG=False, el middleware inyecta todas las cabeceras.
        with override_settings(DEBUG=False):
            response = self.client.get("/ruta-inexistente-csp/")
        self.assertEqual(response["Content-Security-Policy"], EXPECTED_CSP)
        self.assertEqual(
            response["Permissions-Policy"],
            "camera=(), microphone=(), geolocation=(), interest-cohort=()",
        )
        self.assertEqual(response["Cross-Origin-Opener-Policy"], "same-origin")
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response["X-Frame-Options"], "DENY")
        self.assertEqual(response["Referrer-Policy"], "strict-origin-when-cross-origin")

    @override_settings(DEBUG=True, SECURE_SSL_REDIRECT=False)
    def test_csp_en_debug_http_omite_upgrade_insecure_requests_salvo_https(self):
        http_resp = self.client.get(reverse("core:cota"))
        self.assertNotIn("upgrade-insecure-requests", http_resp["Content-Security-Policy"])

        https_resp = self.client.get(reverse("core:cota"), secure=True)
        self.assertEqual(https_resp["Content-Security-Policy"], EXPECTED_CSP)

    @override_settings(
        DEBUG=False,
        SECURE_SSL_REDIRECT=True,
        SECURE_PROXY_SSL_HEADER=("HTTP_X_FORWARDED_PROTO", "https"),
    )
    def test_proxy_ssl_header_evita_bucle_de_redirecciones_https(self):
        http_resp = self.client.get("/robots.txt")
        self.assertEqual(http_resp.status_code, 301)
        self.assertTrue(http_resp["Location"].startswith("https://"))

        proxied_https = self.client.get("/robots.txt", HTTP_X_FORWARDED_PROTO="https")
        self.assertEqual(proxied_https.status_code, 200)

    def test_clasificacion_de_enlaces_internos_y_externos(self):
        self.assertFalse(es_url_externa("/servicios/ia-generativa-y-agentes/"))
        self.assertFalse(es_url_externa("#contacto"))
        self.assertFalse(es_url_externa("mailto:contacto@blandskron.com"))
        self.assertFalse(es_url_externa("tel:+56956460650"))
        self.assertFalse(es_url_externa("https://blandskron.cl/contacto/"))
        self.assertFalse(es_url_externa("https://www.blandskron.cl/privacidad/"))
        self.assertFalse(es_url_externa("https://BLANDSKRON.CL./empresa/"))
        self.assertFalse(
            es_url_externa("http://staging.blandskron.cl/contacto/", current_host="staging.blandskron.cl")
        )

        # blandskron.com es externo respecto a blandskron.cl
        self.assertTrue(es_url_externa("https://blandskron.com/"))
        self.assertTrue(es_url_externa("https://github.com/Blandskron/agnara"))
        self.assertTrue(es_url_externa("//blandskron.com/blog/"))
        self.assertTrue(es_url_externa("https:\\\\atacante.ejemplo/phishing"))

    @override_settings(ALLOWED_HOSTS=["blandskron.cl"])
    def test_filtro_es_externo_y_tag_atributos_enlace_externo(self):
        tpl = Template(
            "{% load core_links %}"
            "{{ url_ext|es_externo }}|{{ url_int|es_externo }}|"
            "{% atributos_enlace_externo url_ext %}|{% atributos_enlace_externo url_int %}"
        )
        req = RequestFactory().get("/", HTTP_HOST="blandskron.cl")
        rendered = tpl.render(
            Context(
                {
                    "request": req,
                    "url_ext": "https://blandskron.com/credenciales/",
                    "url_int": "/servicios/",
                }
            )
        )
        self.assertEqual(
            rendered,
            'True|False|target="_blank" rel="noopener noreferrer"|',
        )

    def test_check_deploy_solo_emite_w021_con_variables_de_ejemplo(self):
        env = {k: v for k, v in os.environ.items() if not k.startswith(("DJANGO_", "PYTEST_"))}
        env.update(
            {
                "DJANGO_SECRET_KEY": (
                    "clave-de-prueba-segura-con-mas-de-cincuenta-caracteres-variados-1234567890"
                ),
                "DJANGO_DEBUG": "false",
                "DJANGO_ALLOWED_HOSTS": "blandskron.cl,www.blandskron.cl",
                "DJANGO_CSRF_TRUSTED_ORIGINS": "https://blandskron.cl",
                "DJANGO_SECURE_SSL_REDIRECT": "true",
                "DJANGO_ADMIN_PATH": "panel-bsk",
            }
        )
        proc = subprocess.run(
            [sys.executable, "manage.py", "check", "--deploy"],
            cwd=settings.BASE_DIR,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        combined = f"{proc.stdout}\n{proc.stderr}"
        self.assertIn("security.W021", combined)
        self.assertIn("1 issue", combined)


class IpClienteYAdminRateLimitTests(TestCase):
    def setUp(self):
        cache.clear()

    def tearDown(self):
        cache.clear()

    def test_obtener_ip_cliente_respeta_flag_trust_proxy(self):
        factory = RequestFactory()
        req = factory.get(
            "/",
            REMOTE_ADDR="127.0.0.1",
            HTTP_X_FORWARDED_FOR="203.0.113.10, 10.0.0.1",
            HTTP_CF_CONNECTING_IP="198.51.100.5",
        )
        with override_settings(TRUST_PROXY_IP_HEADERS=False):
            self.assertEqual(obtener_ip_cliente(req), "127.0.0.1")

        with override_settings(TRUST_PROXY_IP_HEADERS=True):
            self.assertEqual(obtener_ip_cliente(req), "198.51.100.5")

        req_xff = factory.get(
            "/",
            REMOTE_ADDR="127.0.0.1",
            HTTP_X_FORWARDED_FOR="203.0.113.10, 10.0.0.1",
        )
        with override_settings(TRUST_PROXY_IP_HEADERS=True):
            self.assertEqual(obtener_ip_cliente(req_xff), "203.0.113.10")

    @override_settings(ADMIN_LOGIN_MAX_ATTEMPTS=3, ADMIN_LOGIN_WINDOW_SECONDS=600)
    def test_admin_login_bloquea_tras_intentos_fallidos_y_reinicia_al_autenticar(self):
        User = get_user_model()
        User.objects.create_superuser(
            username="admin_test", email="admin@example.com", password="ClaveSegura!2026"
        )
        login_url = reverse("admin:login")

        for _ in range(3):
            resp = self.client.post(
                login_url,
                {"username": "admin_test", "password": "incorrecta"},
                REMOTE_ADDR="198.51.100.20",
            )
            self.assertEqual(resp.status_code, 200)

        bloqueado = self.client.post(
            login_url,
            {"username": "admin_test", "password": "ClaveSegura!2026"},
            REMOTE_ADDR="198.51.100.20",
        )
        self.assertEqual(bloqueado.status_code, 429)
        self.assertEqual(bloqueado["Retry-After"], "600")

        # Otra IP distinta puede autenticarse normalmente y limpia su contador.
        self.client.post(
            login_url,
            {"username": "admin_test", "password": "incorrecta"},
            REMOTE_ADDR="198.51.100.21",
        )
        ok = self.client.post(
            login_url,
            {"username": "admin_test", "password": "ClaveSegura!2026"},
            REMOTE_ADDR="198.51.100.21",
        )
        self.assertEqual(ok.status_code, 302)
