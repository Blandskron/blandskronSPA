import importlib

from django.conf import settings
from django.test import SimpleTestCase


class DespliegueDockerYPassengerTests(SimpleTestCase):
    def setUp(self):
        self.repo_root = settings.BASE_DIR.parent

    def test_passenger_wsgi_importa_application_operable(self):
        module = importlib.import_module("passenger_wsgi")
        self.assertTrue(callable(module.application))

    def test_archivos_docker_configurados_para_web_y_sin_secretos(self):
        dockerfile = (self.repo_root / "Dockerfile").read_text(encoding="utf-8")
        compose = (self.repo_root / "docker-compose.yml").read_text(encoding="utf-8")
        entrypoint = (self.repo_root / "docker-entrypoint.sh").read_text(encoding="utf-8")
        dockerignore = (self.repo_root / ".dockerignore").read_text(encoding="utf-8")

        self.assertIn("FROM python:3.13-slim", dockerfile)
        self.assertIn("WORKDIR /app/web", dockerfile)
        self.assertIn("USER appuser", dockerfile)
        self.assertIn("HEALTHCHECK", dockerfile)
        self.assertNotIn("libpq-dev", dockerfile)

        example_prod = (self.repo_root / "web" / "example.env").read_text(encoding="utf-8")
        self.assertIn("DJANGO_DEBUG=false", example_prod)
        self.assertNotIn("\nDJANGO_DEBUG=true", example_prod)
        self.assertNotIn("\n#DJANGO_DEBUG=true", example_prod)
        self.assertTrue((self.repo_root / "web" / "example.local.env").is_file())

        self.assertIn("blandskron/blandskron-cl", compose)
        self.assertIn("127.0.0.1:8000:8000", compose)

        self.assertIn("manage.py migrate --noinput", entrypoint)
        self.assertIn("manage.py collectstatic --noinput", entrypoint)
        self.assertIn("gunicorn config.wsgi:application", entrypoint)

        self.assertIn("**/.env", dockerignore)
        self.assertIn("**/*.sqlite3", dockerignore)

    def test_workflow_ci_django_configurado_con_python_313_y_e2e(self):
        workflow_path = self.repo_root / ".github" / "workflows" / "django.yml"
        self.assertTrue(workflow_path.is_file())
        workflow = workflow_path.read_text(encoding="utf-8")
        for fragment in (
            'python-version: "3.13"',
            "ruff check .",
            "ruff format --check .",
            "manage.py check --deploy",
            "manage.py makemigrations --check --dry-run",
            "pytest apps",
            "playwright install --with-deps chromium",
        ):
            self.assertIn(fragment, workflow)
