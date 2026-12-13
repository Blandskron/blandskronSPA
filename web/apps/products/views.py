from django.conf import settings
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .catalog import LANGUAGES, PRODUCTS
from .releases import load_releases


def especial_context(product, sections, home, lang, english):
    """Datos del header y footer especiales (templates/especial/) para un producto."""

    def section(key):
        return (home + "/" + key, sections[key][0])

    def item(key):
        url, label = section(key)
        return (label, url)

    repo = "https://github.com/" + product["repo"]
    return {
        "nombre": product["name"],
        "inicio": home,
        "descripcion": sections[""][1],
        "nav": [section(key) for key in ("docs", "changelog", "support", "security")],
        "cta": section("download"),
        "columnas": [
            ("Product" if english else "Producto", [item("download"), item("docs"), item("changelog")]),
            (
                "Help" if english else "Ayuda",
                [item("support"), item("security"), ("GitHub Issues", repo + "/issues")],
            ),
            (
                "Legal",
                [
                    item("terms"),
                    item("privacy"),
                    ("Source on GitHub" if english else "Código en GitHub", repo),
                ],
            ),
        ],
    }


@require_safe
def product_page(request, slug, lang, section):
    product = PRODUCTS[slug]
    sections = product["content"](lang)
    title, description, blocks, links = sections[section]
    home = "/" + LANGUAGES[lang] + slug
    suffix = "/" + section if section else ""
    canonical = settings.SITE_URL + home + suffix
    especial = especial_context(product, sections, home, lang, english=lang == "en")
    especial["idioma"] = {
        "url": "/" + LANGUAGES["es" if lang == "en" else "en"] + slug + suffix,
        "lang": "es" if lang == "en" else "en",
        "label": "Español" if lang == "en" else "English",
    }
    releases = []
    if section in ("download", "changelog"):
        releases = load_releases(slug, product["repo"])
    return render(
        request,
        "products/page.html",
        dict(
            product=product,
            section=section,
            home=home,
            english=lang == "en",
            hero=f"products/_{slug}.html",
            especial=especial,
            language="en" if lang == "en" else "es-CL",
            alternatives={key: "/" + prefix + slug + suffix for key, prefix in LANGUAGES.items()},
            nav=[(home + "/" + key, value[0]) for key, value in sections.items() if key],
            sections=sections,
            title=title,
            page_title=f"{title} · {product['name']} | BLANDSKRON",
            page_description=description,
            canonical_url=canonical,
            blocks=blocks,
            links=links,
            releases=releases,
            structured_data={
                "@context": "https://schema.org",
                "@type": "WebPage" if section else "SoftwareApplication",
                "name": title if section else product["name"],
                "url": canonical,
                "description": description,
                "inLanguage": lang,
            },
        ),
    )
