"""Cobertura del adaptador KDS en documentos públicos, errores y administración."""

import pytest
from django.template.loader import render_to_string
from django.urls import reverse

from apps.casos.tests.test_casos import _crear_caso
from apps.contacto.views import SESION_ENVIADO
from apps.core.tests.test_qa_rutas_y_consistencia import RUTAS_HTML_PUBLICAS
from apps.core.views import error_403, error_500


def documentos(client, admin_client, rf, settings):
    caso = _crear_caso(slug="primero")
    _crear_caso(slug="segundo")
    session = client.session
    session[SESION_ENVIADO] = True
    session.save()
    for path in (*RUTAS_HTML_PUBLICAS, "/casos/", caso.get_absolute_url(), "/contacto/gracias/", "/_cota/"):
        settings.DEBUG = path == "/_cota/"
        response = client.get(path)
        assert response.status_code == 200, path
        yield path, response.content, False
    settings.DEBUG = False
    yield "403", error_403(rf.get("/")).content, False
    yield "404", client.get("/inexistente/").content, False
    yield "500", error_500(rf.get("/")).content, False
    yield "503", render_to_string("errors/503.html"), False
    for view in ("login", "index", "casos_caso_changelist", "contacto_lead_changelist", "casos_caso_add"):
        response = (client if view == "login" else admin_client).get(reverse("admin:" + view))
        assert response.status_code == 200, view
        yield view, response.content, True


@pytest.mark.django_db(transaction=True)
def test_cobertura_kron(client, admin_client, rf, settings, live_server, page):
    """Alterar un token solo en el navegador debe cambiar una medida real de cada vista."""
    page.set_viewport_size({"width": 320, "height": 800})
    page.emulate_media(reduced_motion="reduce")
    url = live_server.url + "/prueba-kron/"
    for nombre, html, admin in documentos(client, admin_client, rf, settings):
        page.route(
            url,
            lambda route, request, body=html: route.fulfill(
                body=body, content_type="text/html; charset=utf-8"
            ),
            times=1,
        )
        page.goto(url)
        for tema in ("light", "dark"):
            page.emulate_media(color_scheme=tema)
            medidas = page.evaluate(
                """({admin, tema}) => {
                const root = document.documentElement;
                root.dataset.theme = tema;
                const el = document.querySelector(admin ? '.bsk-admin-brand-link' : 'main .wrap');
                const login = document.body.classList.contains('login');
                const adminToken = login ? '--kron-space-2' : '--kron-space-3';
                const token = admin ? adminToken : '--kron-space-4';
                const prop = admin ? 'columnGap' : 'paddingLeft';
                const initial = getComputedStyle(el)[prop];
                root.style.setProperty(token, '31px');
                const changed = getComputedStyle(el)[prop];
                root.style.removeProperty(token);
                return [initial, changed, getComputedStyle(el)[prop]];
            }""",
                {"admin": admin, "tema": tema},
            )
            esperado = "16px"
            if admin:
                esperado = "8px" if nombre == "login" else "12px"
            assert medidas == [esperado, "31px", esperado], (nombre, tema, medidas)
