import os

import pytest

from apps.products.catalog import pages
from tests.e2e.conftest import assert_sin_desborde_horizontal, assert_sin_violaciones_graves


@pytest.mark.django_db(transaction=True)
@pytest.mark.parametrize("width", [320, 390, 768, 1024, 1440])
@pytest.mark.parametrize("theme", ["light", "dark"])
def test_products(live_server, page, axe, width, theme):
    page.emulate_media(color_scheme=theme)
    page.set_viewport_size({"width": width, "height": 900})
    for route, params in pages():
        url = f"{live_server.url}/{route}"
        assert page.goto(url).status == 200
        assert page.reload().status == 200
        assert page.locator("html").get_attribute("data-theme") == theme
        assert page.locator("html").get_attribute("lang").startswith(params["lang"])
        assert page.locator("h1").count() == 1
        assert page.locator("footer a[href$='/privacy']").count() == 1
        assert page.locator("footer a[href$='/support']").count() == 1
        assert page.locator("link[rel=canonical]").get_attribute("href").endswith("/" + route)
        assert_sin_desborde_horizontal(page, url)
        assert_sin_violaciones_graves(axe, page, url)
        if not params["section"]:
            assert page.locator(".product-screen img").evaluate("el=>el.naturalWidth") > 0
            capturar = params["slug"] == "kroncode" and params["lang"] == "es" and width in (390, 1440)
            if os.getenv("PRODUCT_SCREENSHOTS") and capturar:
                page.screenshot(path=f"../preview-{theme}-{width}.png", full_page=True)
