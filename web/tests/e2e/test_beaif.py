import pytest

from apps.beaif.content import rutas
from tests.e2e.conftest import assert_sin_desborde_horizontal, assert_sin_violaciones_graves


@pytest.mark.django_db(transaction=True)
@pytest.mark.parametrize("width", [320, 390, 768, 1024, 1440])
@pytest.mark.parametrize("theme", ["light", "dark"])
def test_beaif(live_server, page, axe, width, theme):
    page.emulate_media(color_scheme=theme)
    page.set_viewport_size({"width": width, "height": 900})
    for ruta in rutas():
        url = f"{live_server.url}{ruta}"
        assert page.goto(url).status == 200
        assert page.locator("html").get_attribute("data-theme") == theme
        assert page.locator("h1").count() == 1
        assert page.locator("#theme-btn").count() == 1
        assert page.locator(".sep").count() >= 2
        assert_sin_desborde_horizontal(page, url)
        assert_sin_violaciones_graves(axe, page, url)
