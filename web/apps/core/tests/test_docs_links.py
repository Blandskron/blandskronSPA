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

    def test_enlaces_de_agents_md_y_web_readme_resuelven(self):
        repo_root = settings.BASE_DIR.parent
        self._assert_markdown_links_resolve(repo_root / "AGENTS.md")
        self._assert_markdown_links_resolve(settings.BASE_DIR / "README.md")
