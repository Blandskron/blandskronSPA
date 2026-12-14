import re
from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase

MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


class DocumentacionYEnlacesMarkdownTests(SimpleTestCase):
    def _assert_markdown_links_resolve(self, md_path: Path) -> None:
        self.assertTrue(md_path.is_file(), f"No existe {md_path}")
        content = md_path.read_text(encoding="utf-8")
        for raw_target in MARKDOWN_LINK_RE.findall(content):
            target = raw_target.strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel_file = target.split("#", 1)[0]
            if not rel_file:
                continue
            resolved = (md_path.parent / rel_file).resolve()
            self.assertTrue(
                resolved.exists(),
                f"Enlace Markdown roto en {md_path.name}: '{raw_target}' -> {resolved}",
            )

    def test_enlaces_de_toda_la_documentacion_resuelven(self) -> None:
        repo_root = settings.BASE_DIR.parent
        ignorar = {".git", ".venv", "node_modules", "staticfiles", "test-results", ".claude"}
        docs = [p for p in repo_root.rglob("*.md") if not ignorar & set(p.relative_to(repo_root).parts)]
        self.assertGreaterEqual(len(docs), 9)
        for doc in docs:
            with self.subTest(doc=str(doc.relative_to(repo_root))):
                self._assert_markdown_links_resolve(doc)

    def test_skill_sistema_visual_v2_bajo_120_lineas_y_enlaces_validos(self) -> None:
        repo_root = settings.BASE_DIR.parent
        skill_path = repo_root / ".agents" / "skills" / "blandskron-cl-v2" / "SKILL.md"
        self._assert_markdown_links_resolve(skill_path)
        lines = skill_path.read_text(encoding="utf-8").splitlines()
        self.assertLess(len(lines), 120)
