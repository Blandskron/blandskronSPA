import re
import tempfile
from pathlib import Path

from django.contrib.staticfiles.storage import storages
from django.core.management import call_command
from django.http import HttpResponse
from django.test import RequestFactory, SimpleTestCase, override_settings
from whitenoise.middleware import WhiteNoiseMiddleware

HASHED_CSS_RE = re.compile(r"^/static/css/tokens\.[0-9a-f]{12}\.css$")


class WhiteNoiseStaticFilesTests(SimpleTestCase):
    # response.close() emite request_finished -> close_old_connections; si otra prueba ya
    # abrió la conexión SQLite (p. ej. apps.contacto), pytest-django exige permitir la BD.
    databases = {"default"}

    def test_collectstatic_genera_hash_y_whitenoise_sirve_cache_inmutable(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            manifest_storages = {
                "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
                "staticfiles": {
                    "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
                },
            }
            with override_settings(
                DEBUG=False,
                STATIC_ROOT=Path(tmp_dir),
                STORAGES=manifest_storages,
                WHITENOISE_MAX_AGE=31536000,
            ):
                call_command("collectstatic", "--noinput", verbosity=0)
                hashed_url = storages["staticfiles"].url("css/tokens.css")
                self.assertRegex(hashed_url, HASHED_CSS_RE)

                middleware = WhiteNoiseMiddleware(lambda req: HttpResponse("fallback", status=404))
                request = RequestFactory().get(hashed_url)
                response = middleware(request)
                try:
                    self.assertEqual(response.status_code, 200)
                    cache_control = response["Cache-Control"]
                    self.assertIn("max-age=31536000", cache_control)
                    self.assertIn("immutable", cache_control)
                finally:
                    response.close()
