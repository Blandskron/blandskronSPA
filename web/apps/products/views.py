from django.conf import settings
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .catalog import LANGUAGES, PRODUCTS
from .releases import load_releases


@require_safe
def product_page(request, slug, lang, section):
    product = PRODUCTS[slug]
    sections = product["content"](lang)
    title, description, blocks, links = sections[section]
    home = "/" + LANGUAGES[lang] + slug
    suffix = "/" + section if section else ""
    canonical = settings.SITE_URL + home + suffix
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
