"""Pruebas de BSK-056: ContactoForm, vistas PRG, anti-spam y form.js."""

from django.conf import settings
from django.core import mail
from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from apps.contacto.forms import ContactoForm
from apps.contacto.models import Lead
from apps.contacto.services import (
    generar_marca_tiempo,
    hash_ip_cliente,
    normalizar_origen_interno,
    resolver_necesidad_preseleccionada,
    validar_marca_tiempo,
)

LOCMEM = "django.core.mail.backends.locmem.EmailBackend"


def datos_validos(**extra: str) -> dict[str, str]:
    datos = {
        "nombre": "Ana Pérez",
        "correo": "Ana@Empresa.CL",
        "empresa": "Empresa SpA",
        "cargo": "Gerenta TI",
        "telefono": "+56 9 1234 5678",
        "necesidad": "rag",
        "mensaje": "Queremos un asistente RAG sobre nuestros manuales internos.",
        "consentimiento": "on",
        "sitio_web": "",
        "marca_tiempo": generar_marca_tiempo(desfase_segundos=5),
        "origen": "/servicios/rag-y-conocimiento-corporativo/",
    }
    datos.update(extra)
    return datos


@override_settings(EMAIL_BACKEND=LOCMEM, CONTACT_NOTIFY_EMAIL="equipo@blandskron.test")
class ContactoVistaTests(TestCase):
    def setUp(self) -> None:
        cache.clear()
        self.url = reverse("contacto:formulario")

    def test_get_renderiza_formulario_completo_y_form_js(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn("Agenda una reunión con nuestro equipo.", html)
        self.assertIn('method="post"', html)
        self.assertIn("data-contact-form", html)
        self.assertIn('name="csrfmiddlewaretoken"', html)
        self.assertIn('class="honeypot"', html)
        self.assertIn('name="sitio_web"', html)
        self.assertIn('name="marca_tiempo"', html)
        self.assertIn('href="/privacidad/"', html)
        self.assertIn("js/form.js", html)
        self.assertIn("Solicitar reunión", html)
        self.assertNotIn("style=", html)
        self.assertNotIn("onclick", html)
        self.assertEqual(html.count('class="chip"'), 8)

    def test_preseleccion_por_clave_y_por_slug(self):
        response = self.client.get(self.url, {"necesidad": "ciberseguridad"})
        self.assertEqual(response.context["form"].initial["necesidad"], "ciberseguridad")
        response = self.client.get(self.url, {"necesidad": "cloud-y-devops"})
        self.assertEqual(response.context["form"].initial["necesidad"], "servicios_ti")
        response = self.client.get(self.url, {"necesidad": "<script>"})
        self.assertEqual(response.context["form"].initial["necesidad"], "agentes_ia")

    def test_envio_valido_guarda_lead_envia_correos_y_redirige_prg(self):
        response = self.client.post(self.url, datos_validos())
        self.assertRedirects(response, reverse("contacto:gracias"))

        lead = Lead.objects.get()
        self.assertEqual(lead.correo, "ana@empresa.cl")
        self.assertEqual(lead.necesidad, Lead.Necesidad.RAG)
        self.assertEqual(lead.origen, "/servicios/rag-y-conocimiento-corporativo/")
        self.assertEqual(lead.version_politica, settings.POLITICA_PRIVACIDAD_VERSION)
        self.assertIsNotNone(lead.consentimiento_en)
        self.assertEqual(lead.estado, Lead.Estado.NUEVO)
        self.assertEqual(len(mail.outbox), 2)

        gracias = self.client.get(reverse("contacto:gracias"))
        self.assertEqual(gracias.status_code, 200)
        html = gracias.content.decode("utf-8")
        self.assertIn("Recibimos tu solicitud.", html)
        self.assertIn("ana@empresa.cl", html)
        self.assertIn('<meta name="robots" content="noindex, nofollow">', html)

    def test_gracias_sin_envio_previo_redirige_al_formulario(self):
        response = self.client.get(reverse("contacto:gracias"))
        self.assertRedirects(response, self.url)

    def test_envio_invalido_muestra_errores_accesibles_y_no_guarda(self):
        response = self.client.post(
            self.url,
            datos_validos(nombre="", correo="no-es-correo", mensaje="corto", consentimiento=""),
        )
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        self.assertIn('id="form-error-summary"', html)
        self.assertIn('aria-invalid="true"', html)
        self.assertIn("Debes aceptar la política de privacidad", html)
        self.assertEqual(Lead.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)
        # La marca temporal se renueva para el siguiente intento.
        self.assertNotEqual(response.context["form"].data["marca_tiempo"], "")

    def test_honeypot_responde_exito_silencioso_sin_guardar_ni_enviar(self):
        response = self.client.post(self.url, datos_validos(sitio_web="https://spam.example"))
        self.assertRedirects(response, reverse("contacto:gracias"))
        self.assertEqual(Lead.objects.count(), 0)
        self.assertEqual(len(mail.outbox), 0)

    def test_envio_antes_de_3_segundos_es_rechazado(self):
        response = self.client.post(self.url, datos_validos(marca_tiempo=generar_marca_tiempo()))
        self.assertEqual(response.status_code, 200)
        self.assertIn("espera al menos 3 segundos", response.content.decode("utf-8"))
        self.assertEqual(Lead.objects.count(), 0)

    def test_marca_tiempo_ausente_o_manipulada_es_rechazada(self):
        for token in ("", "abc", generar_marca_tiempo(desfase_segundos=5) + "x"):
            response = self.client.post(self.url, datos_validos(marca_tiempo=token))
            self.assertEqual(response.status_code, 200)
        self.assertEqual(Lead.objects.count(), 0)

    def test_rate_limit_bloquea_el_sexto_envio_en_la_hora(self):
        for _ in range(5):
            response = self.client.post(self.url, datos_validos())
            self.assertEqual(response.status_code, 302)
        sexto = self.client.post(self.url, datos_validos())
        self.assertEqual(sexto.status_code, 429)
        self.assertIn("límite de 5 solicitudes por hora", sexto.content.decode("utf-8"))
        self.assertEqual(Lead.objects.count(), 5)

    def test_rate_limit_es_por_ip(self):
        for _ in range(5):
            self.client.post(self.url, datos_validos(), REMOTE_ADDR="10.0.0.1")
        otra_ip = self.client.post(self.url, datos_validos(), REMOTE_ADDR="10.0.0.2")
        self.assertEqual(otra_ip.status_code, 302)

    def test_origen_externo_se_reemplaza_por_ruta_por_defecto(self):
        self.client.post(self.url, datos_validos(origen="https://malicioso.example/x"))
        self.assertEqual(Lead.objects.get().origen, "/contacto/")

    def test_csrf_obligatorio(self):
        cliente = Client(enforce_csrf_checks=True)
        response = cliente.post(self.url, datos_validos())
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Lead.objects.count(), 0)

    def test_csrf_valido_permite_envio(self):
        cliente = Client(enforce_csrf_checks=True)
        cliente.get(self.url)
        token = cliente.cookies[settings.CSRF_COOKIE_NAME].value
        response = cliente.post(self.url, datos_validos(csrfmiddlewaretoken=token))
        self.assertEqual(response.status_code, 302)

    def test_metodo_no_permitido(self):
        self.assertEqual(self.client.put(self.url).status_code, 405)
        self.assertEqual(self.client.post(reverse("contacto:gracias")).status_code, 405)


class ContactoServiciosTests(TestCase):
    def test_marca_tiempo_firmada(self):
        self.assertTrue(validar_marca_tiempo(generar_marca_tiempo(desfase_segundos=3.5)))
        self.assertFalse(validar_marca_tiempo(generar_marca_tiempo()))
        self.assertFalse(validar_marca_tiempo(generar_marca_tiempo(desfase_segundos=90000)))

    def test_hash_ip_no_expone_la_ip(self):
        request = Client().get("/").wsgi_request
        request.META["REMOTE_ADDR"] = "203.0.113.7"
        digest = hash_ip_cliente(request)
        self.assertEqual(len(digest), 64)
        self.assertNotIn("203.0.113.7", digest)

    def test_normalizar_origen(self):
        self.assertEqual(normalizar_origen_interno("/empresa/"), "/empresa/")
        for malo in ("//evil.example", "https://evil.example/", "/\\evil", "javascript:alert(1)", ""):
            self.assertEqual(normalizar_origen_interno(malo), "/contacto/")

    def test_resolver_necesidad_no_acepta_otro(self):
        self.assertEqual(resolver_necesidad_preseleccionada("otro"), "agentes_ia")
        self.assertEqual(resolver_necesidad_preseleccionada("DATOS"), "datos")

    def test_nombre_con_salto_de_linea_es_invalido(self):
        form = ContactoForm(datos_validos(nombre="Ana\nBcc: x@y.z"))
        self.assertFalse(form.is_valid())
        self.assertIn("nombre", form.errors)

    def test_form_js_existe_y_protege_doble_envio(self):
        js = (settings.BASE_DIR / "static" / "js" / "form.js").read_text(encoding="utf-8")
        self.assertIn("data-submitting", js)
        self.assertIn("form-error-summary", js)
        self.assertIn("pageshow", js)
