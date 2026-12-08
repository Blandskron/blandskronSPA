import re
import xml.etree.ElementTree as ET

from django.conf import settings
from django.test import SimpleTestCase, override_settings
from django.urls import reverse

from apps.core.views import SPRITE_ICONS

SVG_NS = "{http://www.w3.org/2000/svg}"
HEX_COLOR_RE = re.compile(r"#[0-9a-fA-F]{3,8}\b")


class SpriteIconosTests(SimpleTestCase):
    def setUp(self):
        self.sprite_path = settings.BASE_DIR / "static" / "icons" / "sprite.svg"
        self.whatsapp_path = settings.BASE_DIR / "static" / "brand" / "whatsapp-glyph.svg"

    def test_sprite_contiene_todos_los_simbolos_sin_colores_fijos_y_bajo_1kb(self):
        self.assertTrue(self.sprite_path.is_file())
        raw = self.sprite_path.read_text(encoding="utf-8")
        self.assertEqual(HEX_COLOR_RE.findall(raw), [])
        self.assertNotIn("<style", raw.lower())

        ET.register_namespace("", "http://www.w3.org/2000/svg")
        root = ET.fromstring(raw)
        symbols = {el.attrib["id"]: el for el in root.findall(f"{SVG_NS}symbol")}
        for expected_id in SPRITE_ICONS:
            self.assertIn(expected_id, symbols, f"Falta <symbol id='{expected_id}'> en sprite.svg")

        for sym_id, sym_el in symbols.items():
            serialized = ET.tostring(sym_el, encoding="utf-8")
            self.assertLess(
                len(serialized),
                1024,
                f"El símbolo '{sym_id}' supera 1 KB ({len(serialized)} bytes)",
            )
            self.assertIn(
                b"currentColor",
                serialized,
                f"El símbolo '{sym_id}' debe usar currentColor",
            )

    def test_whatsapp_glyph_valido_y_sin_estilos_inline(self):
        self.assertTrue(self.whatsapp_path.is_file())
        raw = self.whatsapp_path.read_text(encoding="utf-8")
        self.assertEqual(HEX_COLOR_RE.findall(raw), [])
        self.assertNotIn("<style", raw.lower())
        ET.register_namespace("", "http://www.w3.org/2000/svg")
        root = ET.fromstring(raw)
        symbols = {el.attrib["id"] for el in root.findall(f"{SVG_NS}symbol")}
        self.assertIn("whatsapp", symbols)

    @override_settings(DEBUG=True)
    def test_todos_los_iconos_se_renderizan_en_cota(self):
        response = self.client.get(reverse("core:cota"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        for icon_id in SPRITE_ICONS:
            self.assertIn(f"sprite.svg#{icon_id}", html)
        self.assertIn("whatsapp-glyph.svg#whatsapp", html)
