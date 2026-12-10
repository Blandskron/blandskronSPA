from django.apps import apps
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase


class ConfiguracionProyectoTests(SimpleTestCase):
    def test_apps_registradas_con_labels_cortos(self):
        for label in ("core", "servicios", "casos", "contacto"):
            app_config = apps.get_app_config(label)
            self.assertEqual(app_config.name, f"apps.{label}")

    def test_configuracion_regional_y_sitio(self):
        self.assertEqual(settings.LANGUAGE_CODE, "es-cl")
        self.assertEqual(settings.TIME_ZONE, "America/Santiago")
        self.assertTrue(settings.USE_TZ)
        self.assertNotEqual(settings.DJANGO_ADMIN_PATH, "admin")
        self.assertFalse(settings.SITE_URL.startswith("https://www."))
        self.assertIsNotNone(ImproperlyConfigured)

    def test_logging_y_sqlite_wal_configurados(self):
        self.assertIn("apps", settings.LOGGING["loggers"])
        self.assertIn("django.request", settings.LOGGING["loggers"])

        db_opts = settings.DATABASES["default"]["OPTIONS"]
        self.assertEqual(db_opts["timeout"], 20)
        self.assertEqual(db_opts["transaction_mode"], "IMMEDIATE")
        self.assertIn("PRAGMA journal_mode=WAL;", db_opts["init_command"])
        self.assertIn("PRAGMA busy_timeout=5000;", db_opts["init_command"])
